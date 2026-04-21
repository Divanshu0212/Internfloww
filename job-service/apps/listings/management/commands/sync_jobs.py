"""
Management command to manually trigger job sync.

Usage:
    python manage.py sync_jobs                  # sync all sources
    python manage.py sync_jobs --remoteok       # sync RemoteOK only
    python manage.py sync_jobs --arbeitnow      # sync Arbeitnow only
    python manage.py sync_jobs --internshala    # sync Internshala only
"""

from django.core.management.base import BaseCommand
from apps.listings.scrapers.remoteok import scrape_remoteok_jobs
from apps.listings.scrapers.arbeitnow import scrape_arbeitnow_jobs
from apps.listings.scrapers.internshala import scrape_internshala_jobs
from apps.listings.models import Job, Company, Tag
from django.utils.text import slugify


class Command(BaseCommand):
    help = "Sync job listings from RemoteOK, Arbeitnow, and Internshala"

    def add_arguments(self, parser):
        parser.add_argument("--remoteok", action="store_true", help="Sync RemoteOK only")
        parser.add_argument("--arbeitnow", action="store_true", help="Sync Arbeitnow only")
        parser.add_argument("--internshala", action="store_true", help="Sync Internshala only")

    def handle(self, *args, **options):
        do_remoteok = options.get("remoteok", False)
        do_arbeitnow = options.get("arbeitnow", False)
        do_internshala = options.get("internshala", False)

        if not any([do_remoteok, do_arbeitnow, do_internshala]):
            do_remoteok = do_arbeitnow = do_internshala = True

        total_created = 0

        if do_remoteok:
            self.stdout.write("⚡ Scraping RemoteOK jobs...")
            jobs = scrape_remoteok_jobs(tags=["dev", "python", "react"])
            created = self._save_jobs(jobs)
            total_created += created
            self.stdout.write(self.style.SUCCESS(f"  ✅ RemoteOK: {created} new jobs"))

        if do_arbeitnow:
            self.stdout.write("⚡ Scraping Arbeitnow jobs...")
            jobs = scrape_arbeitnow_jobs(pages=3)
            created = self._save_jobs(jobs)
            total_created += created
            self.stdout.write(self.style.SUCCESS(f"  ✅ Arbeitnow: {created} new jobs"))

        if do_internshala:
            self.stdout.write("⚡ Scraping Internshala internships...")
            jobs = scrape_internshala_jobs()
            created = self._save_jobs(jobs)
            total_created += created
            self.stdout.write(self.style.SUCCESS(f"  ✅ Internshala: {created} new internships"))

        self.stdout.write(self.style.SUCCESS(f"\n🎉 Total: {total_created} jobs synced"))

    def _save_jobs(self, jobs: list[dict]) -> int:
        created_count = 0

        for data in jobs:
            external_id = data.get("external_id", "")
            source = data.get("source", "")
            if not external_id:
                continue

            company_name = data.pop("company_name", "Unknown")
            company_logo = data.pop("company_logo", "")
            tags_list = data.pop("tags", [])
            duration = data.pop("duration", "")
            data.pop("posted_at", None)

            # Get or create company
            c_slug = slugify(company_name)[:200]
            company, _ = Company.objects.get_or_create(
                slug=c_slug,
                defaults={"name": company_name, "logo_url": company_logo or ""},
            )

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

            try:
                job, created = Job.objects.update_or_create(
                    external_id=external_id,
                    source=source,
                    defaults=job_defaults,
                )
                if created:
                    created_count += 1

                for tag_name in tags_list[:20]:
                    if tag_name and len(tag_name) <= 50:
                        tag, _ = Tag.objects.get_or_create(name=tag_name.lower()[:50])
                        job.tags.add(tag)

            except Exception as e:
                self.stderr.write(f"  ⚠️  Failed: {data.get('title', '?')} — {e}")

        return created_count
