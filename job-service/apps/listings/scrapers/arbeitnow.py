"""
Arbeitnow Job Scraper
Uses the free Arbeitnow API (https://www.arbeitnow.com/api/job-board-api)
for real job/internship listings.
"""

import requests
from datetime import datetime, timezone as tz
from django.utils.text import slugify
import logging

logger = logging.getLogger(__name__)

ARBEITNOW_API = "https://www.arbeitnow.com/api/job-board-api"
HEADERS = {
    "User-Agent": "InternFlow/1.0",
    "Accept": "application/json",
}


def scrape_arbeitnow_jobs(pages: int = 3) -> list[dict]:
    """
    Fetch jobs from Arbeitnow free API.

    Args:
        pages: Number of pages to fetch (default 3, ~30 jobs)

    Returns list of dicts matching the Job model fields.
    """
    results = []

    for page in range(1, pages + 1):
        try:
            response = requests.get(
                ARBEITNOW_API,
                params={"page": page},
                headers=HEADERS,
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            logger.error(f"Failed to fetch Arbeitnow page {page}: {e}")
            continue
        except Exception as e:
            logger.error(f"Failed to parse Arbeitnow response: {e}")
            continue

        jobs = data.get("data", [])
        if not jobs:
            break

        logger.info(f"Arbeitnow page {page}: {len(jobs)} jobs")

        for job in jobs:
            try:
                parsed = _parse_arbeitnow_job(job)
                if parsed:
                    results.append(parsed)
            except Exception as e:
                logger.warning(f"Failed to parse Arbeitnow job: {e}")
                continue

    logger.info(f"Successfully parsed {len(results)} Arbeitnow jobs")
    return results


def _parse_arbeitnow_job(job: dict) -> dict | None:
    """Parse a single Arbeitnow API job entry."""
    title = job.get("title", "").strip()
    if not title:
        return None

    company_name = job.get("company_name", "Unknown").strip()
    description = job.get("description", "")
    location = job.get("location", "").strip()
    is_remote = job.get("remote", False)
    url = job.get("url", "")
    tags = job.get("tags", [])

    # Determine job type from title/tags
    title_lower = title.lower()
    tags_lower = [t.lower() for t in tags]
    all_text = title_lower + " ".join(tags_lower)

    if any(kw in all_text for kw in ["intern", "internship", "trainee", "apprentice"]):
        job_type = "internship"
    elif any(kw in all_text for kw in ["part-time", "part time", "teilzeit"]):
        job_type = "part_time"
    elif any(kw in all_text for kw in ["contract", "freelance"]):
        job_type = "contract"
    else:
        job_type = "full_time"

    # Parse date
    created_at = job.get("created_at")
    if isinstance(created_at, (int, float)):
        posted_at = datetime.fromtimestamp(created_at, tz=tz.utc)
    elif isinstance(created_at, str):
        try:
            posted_at = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
        except ValueError:
            posted_at = datetime.now(tz=tz.utc)
    else:
        posted_at = datetime.now(tz=tz.utc)

    slug = job.get("slug", slugify(f"{company_name}-{title}")[:250])
    external_id = f"arbeitnow-{slug}"

    return {
        "title": title,
        "company_name": company_name,
        "company_logo": job.get("company_logo", ""),
        "description": description,
        "requirements": "",
        "responsibilities": "",
        "type": job_type,
        "experience_level": "entry",
        "location": location or ("Remote" if is_remote else "Not specified"),
        "is_remote": is_remote,
        "salary_min": None,
        "salary_max": None,
        "salary_currency": "EUR",
        "salary_period": "yearly",
        "tags": tags,
        "application_url": url,
        "source": "arbeitnow",
        "external_id": external_id,
        "posted_at": posted_at,
    }
