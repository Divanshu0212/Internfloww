"""
Celery tasks for syncing job data from external sources.
"""

from celery import shared_task
from .models import Job, Company, Tag
import logging

logger = logging.getLogger(__name__)


def _get_or_create_company(name: str, logo_url: str = "") -> Company:
    """Get or create a company by name."""
    from django.utils.text import slugify

    slug = slugify(name)[:200]
    company, created = Company.objects.get_or_create(
        slug=slug,
        defaults={
            "name": name,
            "logo_url": logo_url or "",
        },
    )
    if not created and logo_url and not company.logo_url:
        company.logo_url = logo_url
        company.save(update_fields=["logo_url"])
    return company


def _save_job(data: dict) -> tuple[bool, bool]:
    """
    Save a scraped job to the database.

    Returns (created: bool, updated: bool)
    """
    from django.utils.text import slugify

    external_id = data.get("external_id", "")
    source = data.get("source", "")

    if not external_id or not source:
        return False, False

    company_name = data.pop("company_name", "Unknown")
    company_logo = data.pop("company_logo", "")
    tags_list = data.pop("tags", [])
    duration = data.pop("duration", "")

    # Get or create the company
    company = _get_or_create_company(company_name, company_logo)

    # Prepare job fields
    job_defaults = {
        "title": data.get("title", ""),
        "company": company,
        "description": data.get("description", ""),
        "requirements": data.get("requirements", ""),
        "responsibilities": data.get("responsibilities", ""),
        "type": data.get("type", "internship"),
        "experience_level": data.get("experience_level", "entry"),
        "location": data.get("location", ""),
        "is_remote": data.get("is_remote", False),
        "salary_min": data.get("salary_min"),
        "salary_max": data.get("salary_max"),
        "salary_currency": data.get("salary_currency", "USD"),
        "salary_period": data.get("salary_period", "monthly"),
        "application_url": data.get("application_url", ""),
        "status": "active",
    }

    if duration:
        job_defaults["duration"] = duration

    job, created = Job.objects.update_or_create(
        external_id=external_id,
        source=source,
        defaults=job_defaults,
    )

    # Attach tags
    for tag_name in tags_list[:20]:  # Limit to 20 tags
        if tag_name and len(tag_name) <= 50:
            tag, _ = Tag.objects.get_or_create(name=tag_name.lower()[:50])
            job.tags.add(tag)

    return created, not created


@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_remoteok_jobs(self):
    """Sync jobs from RemoteOK API."""
    from .scrapers.remoteok import scrape_remoteok_jobs

    logger.info("Starting RemoteOK job sync...")

    try:
        # Scrape with intern-friendly tags
        jobs = scrape_remoteok_jobs(tags=["dev", "python", "react", "engineering"])
    except Exception as e:
        logger.error(f"RemoteOK scraping failed: {e}")
        self.retry(exc=e)
        return

    created, updated, skipped = 0, 0, 0

    for data in jobs:
        try:
            was_created, was_updated = _save_job(data)
            if was_created:
                created += 1
            elif was_updated:
                updated += 1
            else:
                skipped += 1
        except Exception as e:
            logger.warning(f"Failed to save RemoteOK job '{data.get('title', '?')}': {e}")
            skipped += 1

    logger.info(
        f"RemoteOK sync complete: {created} created, {updated} updated, "
        f"{skipped} skipped (total scraped: {len(jobs)})"
    )


@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_arbeitnow_jobs(self):
    """Sync jobs from Arbeitnow API."""
    from .scrapers.arbeitnow import scrape_arbeitnow_jobs

    logger.info("Starting Arbeitnow job sync...")

    try:
        jobs = scrape_arbeitnow_jobs(pages=3)
    except Exception as e:
        logger.error(f"Arbeitnow scraping failed: {e}")
        self.retry(exc=e)
        return

    created, updated, skipped = 0, 0, 0

    for data in jobs:
        try:
            was_created, was_updated = _save_job(data)
            if was_created:
                created += 1
            elif was_updated:
                updated += 1
            else:
                skipped += 1
        except Exception as e:
            logger.warning(f"Failed to save Arbeitnow job '{data.get('title', '?')}': {e}")
            skipped += 1

    logger.info(
        f"Arbeitnow sync complete: {created} created, {updated} updated, "
        f"{skipped} skipped (total scraped: {len(jobs)})"
    )


@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_internshala_jobs(self):
    """Sync internships from Internshala."""
    from .scrapers.internshala import scrape_internshala_jobs

    logger.info("Starting Internshala internship sync...")

    try:
        jobs = scrape_internshala_jobs()
    except Exception as e:
        logger.error(f"Internshala scraping failed: {e}")
        self.retry(exc=e)
        return

    created, updated, skipped = 0, 0, 0

    for data in jobs:
        try:
            was_created, was_updated = _save_job(data)
            if was_created:
                created += 1
            elif was_updated:
                updated += 1
            else:
                skipped += 1
        except Exception as e:
            logger.warning(f"Failed to save Internshala job '{data.get('title', '?')}': {e}")
            skipped += 1

    logger.info(
        f"Internshala sync complete: {created} created, {updated} updated, "
        f"{skipped} skipped (total scraped: {len(jobs)})"
    )


@shared_task
def sync_all_jobs():
    """Trigger all job sync tasks in parallel."""
    sync_remoteok_jobs.delay()
    sync_arbeitnow_jobs.delay()
    sync_internshala_jobs.delay()
    logger.info("All job sync tasks dispatched.")


@shared_task
def expire_old_jobs():
    """Mark jobs past their deadline as expired."""
    from django.utils import timezone
    expired_count = Job.objects.filter(
        status='active',
        application_deadline__lt=timezone.now()
    ).update(status='expired')
    logger.info(f"Expired {expired_count} jobs.")


@shared_task
def update_job_stats():
    """Log job stats summary."""
    total = Job.objects.count()
    active = Job.objects.filter(status='active').count()
    sources = (
        Job.objects.values_list('source', flat=True)
        .distinct()
    )
    logger.info(
        f"Job stats: {total} total, {active} active. "
        f"Sources: {', '.join(s for s in sources if s)}"
    )
