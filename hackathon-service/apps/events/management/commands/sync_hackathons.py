"""
Management command to manually trigger hackathon sync.

Usage:
    python manage.py sync_hackathons          # sync all
    python manage.py sync_hackathons --mlh    # sync only MLH
    python manage.py sync_hackathons --devpost  # sync only Devpost
"""

from django.core.management.base import BaseCommand
from apps.events.scrapers.mlh import scrape_mlh_hackathons
from apps.events.scrapers.devpost import scrape_devpost_hackathons
from apps.events.models import Hackathon, HackathonTag, HackathonTagRelation


class Command(BaseCommand):
    help = "Sync hackathon data from MLH and Devpost"

    def add_arguments(self, parser):
        parser.add_argument("--mlh", action="store_true", help="Sync only MLH")
        parser.add_argument("--devpost", action="store_true", help="Sync only Devpost")

    def handle(self, *args, **options):
        sync_mlh = options.get("mlh", False)
        sync_devpost = options.get("devpost", False)

        # If neither is specified, sync both
        if not sync_mlh and not sync_devpost:
            sync_mlh = True
            sync_devpost = True

        total_created = 0

        if sync_mlh:
            self.stdout.write("⚡ Scraping MLH hackathons...")
            hackathons = scrape_mlh_hackathons()
            created = self._save_hackathons(hackathons, source="mlh")
            total_created += created
            self.stdout.write(self.style.SUCCESS(f"  ✅ MLH: {created} new hackathons added"))

        if sync_devpost:
            self.stdout.write("⚡ Scraping Devpost hackathons...")
            hackathons = scrape_devpost_hackathons(pages=3)
            created = self._save_hackathons(hackathons, source="devpost")
            total_created += created
            self.stdout.write(self.style.SUCCESS(f"  ✅ Devpost: {created} new hackathons added"))

        self.stdout.write(self.style.SUCCESS(f"\n🎉 Total: {total_created} hackathons synced"))

    def _save_hackathons(self, hackathons: list[dict], source: str) -> int:
        created_count = 0

        for data in hackathons:
            external_id = data.pop("external_id", "")
            tags = data.pop("tags", [])

            if not external_id:
                continue

            try:
                obj, created = Hackathon.objects.update_or_create(
                    external_id=external_id,
                    source=source,
                    defaults=data,
                )
                if created:
                    created_count += 1

                for tag_name in tags:
                    if tag_name:
                        tag, _ = HackathonTag.objects.get_or_create(name=tag_name[:50])
                        HackathonTagRelation.objects.get_or_create(hackathon=obj, tag=tag)
            except Exception as e:
                self.stderr.write(f"  ⚠️  Failed: {data.get('title', '?')} — {e}")

        return created_count
