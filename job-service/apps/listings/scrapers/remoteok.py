"""
RemoteOK Job Scraper
Uses the free RemoteOK API (https://remoteok.com/api) for remote internship/job listings.
"""

import requests
from datetime import datetime, timezone as tz
from django.utils.text import slugify
import logging
import re

logger = logging.getLogger(__name__)

REMOTEOK_API = "https://remoteok.com/api"
HEADERS = {
    "User-Agent": "InternFlow/1.0 (internflow.dev; contact@internflow.dev)",
    "Accept": "application/json",
}


def scrape_remoteok_jobs(tags: list[str] | None = None) -> list[dict]:
    """
    Fetch jobs from RemoteOK API.

    Args:
        tags: Optional list of tags to filter by (e.g. ['python', 'react', 'intern'])

    Returns list of dicts matching the Job model fields.
    """
    results = []

    try:
        url = REMOTEOK_API
        if tags:
            url += "?tag=" + ",".join(tags)

        response = requests.get(url, headers=HEADERS, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        logger.error(f"Failed to fetch RemoteOK API: {e}")
        return results
    except Exception as e:
        logger.error(f"Failed to parse RemoteOK response: {e}")
        return results

    # First item is metadata, skip it
    jobs = data[1:] if len(data) > 1 else []
    logger.info(f"RemoteOK API returned {len(jobs)} jobs")

    for job in jobs:
        try:
            title = job.get("position", "").strip()
            if not title:
                continue

            company_name = job.get("company", "Unknown").strip()
            description = job.get("description", "")
            job_tags = job.get("tags", [])

            # Parse salary
            salary_min, salary_max = _parse_salary(job.get("salary_min"), job.get("salary_max"))

            # Parse date
            posted_epoch = job.get("epoch")
            if posted_epoch:
                posted_at = datetime.fromtimestamp(int(posted_epoch), tz=tz.utc)
            else:
                date_str = job.get("date", "")
                posted_at = _parse_date(date_str)

            # Determine job type
            is_intern = any(
                kw in title.lower()
                for kw in ["intern", "internship", "co-op", "coop", "trainee", "apprentice"]
            )
            job_type = "internship" if is_intern else "full_time"

            location = job.get("location", "Remote").strip() or "Remote"
            apply_url = job.get("apply_url", job.get("url", ""))

            slug_base = slugify(f"{company_name}-{title}")[:250]
            external_id = f"remoteok-{job.get('id', slug_base)}"

            results.append({
                "title": title,
                "company_name": company_name,
                "company_logo": job.get("company_logo", ""),
                "description": description,
                "requirements": "",
                "responsibilities": "",
                "type": job_type,
                "experience_level": "entry",
                "location": location,
                "is_remote": True,
                "salary_min": salary_min,
                "salary_max": salary_max,
                "salary_currency": "USD",
                "salary_period": "yearly",
                "tags": job_tags,
                "application_url": apply_url,
                "source": "remoteok",
                "external_id": external_id,
                "posted_at": posted_at,
            })

        except Exception as e:
            logger.warning(f"Failed to parse RemoteOK job: {e}")
            continue

    logger.info(f"Successfully parsed {len(results)} RemoteOK jobs")
    return results


def _parse_salary(min_val, max_val) -> tuple[float | None, float | None]:
    """Parse salary values from API response."""
    def _to_float(v):
        if v is None:
            return None
        try:
            return float(str(v).replace(",", ""))
        except (ValueError, TypeError):
            return None

    return _to_float(min_val), _to_float(max_val)


def _parse_date(date_str: str) -> datetime:
    """Parse date from RemoteOK."""
    if not date_str:
        return datetime.now(tz=tz.utc)

    formats = [
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt).replace(tzinfo=tz.utc)
        except ValueError:
            continue

    return datetime.now(tz=tz.utc)
