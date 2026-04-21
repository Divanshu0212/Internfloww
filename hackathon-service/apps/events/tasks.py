"""
Celery tasks for syncing hackathon data from external sources.
"""

from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_mlh_events(self):
    """Sync hackathons from MLH website."""
    from .scrapers.mlh import scrape_mlh_hackathons
    from .models import Hackathon

    logger.info("Starting MLH hackathon sync...")

    try:
        hackathons = scrape_mlh_hackathons()
    except Exception as e:
        logger.error(f"MLH scraping failed: {e}")
        self.retry(exc=e)
        return

    created, updated, skipped = 0, 0, 0

    for data in hackathons:
        external_id = data.pop("external_id", "")
        if not external_id:
            skipped += 1
            continue

        try:
            obj, was_created = Hackathon.objects.update_or_create(
                external_id=external_id,
                source="mlh",
                defaults=data,
            )
            if was_created:
                created += 1
            else:
                updated += 1
        except Exception as e:
            logger.warning(f"Failed to save MLH hackathon '{data.get('title', '?')}': {e}")
            skipped += 1

    logger.info(
        f"MLH sync complete: {created} created, {updated} updated, {skipped} skipped "
        f"(total scraped: {len(hackathons)})"
    )


@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_devpost_events(self):
    """Sync hackathons from Devpost website."""
    from .scrapers.devpost import scrape_devpost_hackathons
    from .models import Hackathon, HackathonTag, HackathonTagRelation

    logger.info("Starting Devpost hackathon sync...")

    try:
        hackathons = scrape_devpost_hackathons(pages=3)
    except Exception as e:
        logger.error(f"Devpost scraping failed: {e}")
        self.retry(exc=e)
        return

    created, updated, skipped = 0, 0, 0

    for data in hackathons:
        external_id = data.pop("external_id", "")
        tags_list = data.pop("tags", [])

        if not external_id:
            skipped += 1
            continue

        try:
            obj, was_created = Hackathon.objects.update_or_create(
                external_id=external_id,
                source="devpost",
                defaults=data,
            )

            # Attach tags
            for tag_name in tags_list:
                if tag_name:
                    tag, _ = HackathonTag.objects.get_or_create(
                        name=tag_name[:50]
                    )
                    HackathonTagRelation.objects.get_or_create(
                        hackathon=obj, tag=tag
                    )

            if was_created:
                created += 1
            else:
                updated += 1
        except Exception as e:
            logger.warning(f"Failed to save Devpost hackathon '{data.get('title', '?')}': {e}")
            skipped += 1

    logger.info(
        f"Devpost sync complete: {created} created, {updated} updated, {skipped} skipped "
        f"(total scraped: {len(hackathons)})"
    )


@shared_task
def sync_all_hackathons():
    """Trigger all hackathon sync tasks."""
    sync_mlh_events.delay()
    sync_devpost_events.delay()
    logger.info("All hackathon sync tasks dispatched.")


@shared_task
def update_hackathon_status():
    """Update hackathon statuses based on dates."""
    from django.utils import timezone
    from .models import Hackathon

    now = timezone.now()

    # Mark as ongoing
    ongoing_count = Hackathon.objects.filter(
        status='upcoming',
        start_date__lte=now,
        end_date__gte=now
    ).update(status='ongoing')

    # Mark as completed
    completed_count = Hackathon.objects.filter(
        status__in=['upcoming', 'ongoing'],
        end_date__lt=now
    ).update(status='completed')

    logger.info(
        f"Hackathon status update: {ongoing_count} now ongoing, "
        f"{completed_count} now completed."
    )
