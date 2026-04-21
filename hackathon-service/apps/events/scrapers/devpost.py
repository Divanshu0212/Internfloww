"""
Devpost Hackathon Scraper
Uses the Devpost search API which returns JSON data for hackathon listings.
Falls back to HTML scraping if the API doesn't work.
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta, timezone as tz
from django.utils.text import slugify
import logging
import re

logger = logging.getLogger(__name__)

DEVPOST_API = "https://devpost.com/api/hackathons"
DEVPOST_HTML = "https://devpost.com/hackathons"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/html",
    "X-Requested-With": "XMLHttpRequest",
}


def scrape_devpost_hackathons(pages: int = 3) -> list[dict]:
    """
    Scrape hackathon listings from Devpost.

    Tries the JSON API first, falls back to HTML scraping.
    Returns list of dicts matching the Hackathon model fields.
    """
    # Try JSON API approach first
    results = _fetch_via_api(pages)

    if results:
        logger.info(f"Devpost API returned {len(results)} hackathons")
        return results

    # Fallback: HTML scraping
    logger.info("Devpost API unavailable, falling back to HTML scraping")
    return _fetch_via_html(pages)


def _fetch_via_api(pages: int) -> list[dict]:
    """Attempt to use Devpost's internal API."""
    results = []

    for page in range(1, pages + 1):
        try:
            response = requests.get(
                DEVPOST_API,
                params={
                    "page": page,
                    "status[]": "upcoming",
                    "order_by": "recently-added",
                },
                headers=HEADERS,
                timeout=30,
            )

            if response.status_code != 200:
                logger.info(f"Devpost API returned {response.status_code}")
                return []

            data = response.json()

            hackathons = data.get("hackathons", [])
            if not hackathons:
                break

            for h in hackathons:
                parsed = _parse_api_hackathon(h)
                if parsed:
                    results.append(parsed)

        except Exception as e:
            logger.warning(f"Devpost API page {page} failed: {e}")
            return []

    return results


def _parse_api_hackathon(h: dict) -> dict | None:
    """Parse a Devpost API hackathon object."""
    title = h.get("title", "").strip()
    if not title:
        return None

    url = h.get("url", "")
    thumbnail = h.get("thumbnail_url", "") or h.get("photo", "")
    submission_period = h.get("submission_period_dates", "")
    organization = h.get("organization_name", "Devpost")
    location = h.get("displayed_location", {})

    if isinstance(location, dict):
        location_str = location.get("location", "")
    else:
        location_str = str(location)

    is_online = h.get("online", False)
    event_format = "virtual" if is_online else "in_person"

    prize_amount = None
    prize_text = h.get("prize_amount", "")
    if prize_text:
        m = re.search(r'[\d,]+', str(prize_text).replace(",", ""))
        if m:
            try:
                prize_amount = float(m.group())
            except ValueError:
                pass

    start_date, end_date = _parse_submission_period(submission_period)

    slug = slugify(title)[:280]
    external_id = f"devpost-{slug}"

    # Tags / themes
    themes = h.get("themes", [])
    if isinstance(themes, list):
        tags = [t.get("name", t) if isinstance(t, dict) else str(t) for t in themes]
    else:
        tags = []

    return {
        "title": title,
        "slug": slug,
        "description": h.get("tagline", title),
        "short_description": h.get("tagline", "")[:500],
        "organizer_name": organization,
        "website_url": url,
        "logo_url": thumbnail,
        "format": event_format,
        "location": location_str if not is_online else "",
        "start_date": start_date,
        "end_date": end_date,
        "status": "upcoming",
        "source": "devpost",
        "external_id": external_id,
        "prize_pool": prize_amount,
        "max_participants": h.get("registrations_count", 0),
        "is_featured": h.get("featured", False),
        "tags": tags,
    }


def _fetch_via_html(pages: int) -> list[dict]:
    """Fallback HTML scraping for Devpost."""
    results = []

    for page in range(1, pages + 1):
        try:
            response = requests.get(
                DEVPOST_HTML,
                params={
                    "page": page,
                    "status[]": "upcoming",
                    "order_by": "recently-added",
                },
                headers={
                    "User-Agent": HEADERS["User-Agent"],
                    "Accept": "text/html",
                },
                timeout=30,
            )
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Devpost HTML page {page} failed: {e}")
            continue

        soup = BeautifulSoup(response.text, "lxml")

        # Look for hackathon links
        links = soup.select(
            "a[data-hackathon-slug], a[href*='.devpost.com'], "
            ".hackathon-tile a, .challenge-listing a"
        )

        logger.info(f"Devpost HTML page {page}: found {len(links)} links")

        for link in links:
            try:
                href = link.get("href", "")
                title = link.get_text(strip=True)
                if not title or len(title) < 3 or not href:
                    continue

                slug = slugify(title)[:280]
                external_id = f"devpost-{slug}"

                results.append({
                    "title": title,
                    "slug": slug,
                    "description": title,
                    "short_description": "",
                    "organizer_name": "Devpost",
                    "website_url": href,
                    "logo_url": "",
                    "format": "virtual",
                    "location": "",
                    "start_date": datetime.now(tz=tz.utc),
                    "end_date": datetime.now(tz=tz.utc) + timedelta(days=14),
                    "status": "upcoming",
                    "source": "devpost",
                    "external_id": external_id,
                    "prize_pool": None,
                    "is_featured": False,
                    "tags": [],
                })
            except Exception as e:
                logger.warning(f"Failed to parse Devpost link: {e}")

    # Deduplicate
    seen = set()
    unique = []
    for h in results:
        eid = h["external_id"]
        if eid not in seen:
            seen.add(eid)
            unique.append(h)

    return unique


def _parse_submission_period(text: str) -> tuple[datetime, datetime]:
    """
    Parse Devpost submission period strings.
    e.g., 'Apr 21, 2025 - May 05, 2025'
    """
    now = datetime.now(tz=tz.utc)

    if not text:
        return now, now + timedelta(days=14)

    cleaned = re.sub(r'(\d+)(st|nd|rd|th)', r'\1', text.strip())

    # Try range: "Mon DD, YYYY - Mon DD, YYYY"
    range_match = re.search(
        r'(\w+\s+\d+,?\s*\d{4})\s*[-–]\s*(\w+\s+\d+,?\s*\d{4})', cleaned
    )
    if range_match:
        start = _try_parse(range_match.group(1))
        end = _try_parse(range_match.group(2))
        if start and end:
            return start, end.replace(hour=23, minute=59, second=59)

    # Try single date
    single = re.search(r'(\w+\s+\d+,?\s*\d{4})', cleaned)
    if single:
        dt = _try_parse(single.group(1))
        if dt:
            return dt, dt + timedelta(days=14)

    return now, now + timedelta(days=14)


def _try_parse(date_str: str) -> datetime | None:
    """Try multiple date formats."""
    formats = [
        "%b %d, %Y", "%B %d, %Y",
        "%b %d %Y", "%B %d %Y",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt).replace(tzinfo=tz.utc)
        except ValueError:
            continue
    return None
