"""
MLH Hackathon Scraper
Scrapes upcoming hackathons from https://mlh.io/seasons/2026/events
Uses the actual HTML structure with <a> event cards linking to the hackathon sites.
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone as tz
from django.utils.text import slugify
import logging
import re

logger = logging.getLogger(__name__)

# MLH season URL — uses current year; adjust year as needed
MLH_URLS = [
    "https://mlh.io/seasons/2026/events",
    "https://mlh.io/seasons/2025/events",
]
MLH_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}


def scrape_mlh_hackathons() -> list[dict]:
    """
    Scrape hackathon data from the MLH events page.
    Returns a list of dicts with keys matching the Hackathon model fields.
    """
    results = []
    seen_slugs = set()

    for url in MLH_URLS:
        try:
            response = requests.get(url, headers=MLH_HEADERS, timeout=30)
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Failed to fetch MLH page {url}: {e}")
            continue

        soup = BeautifulSoup(response.text, "lxml")

        # MLH event cards are <div class="event"> or similar containers
        # Each card has links with event info inside
        event_cards = soup.select(".event")
        if not event_cards:
            event_cards = soup.select("[class*='event-wrapper']")
        if not event_cards:
            # Try finding all linking blocks within an events container
            event_cards = soup.select("a[href*='utm_source=mlh']")

        logger.info(f"Found {len(event_cards)} MLH event elements from {url}")

        for card in event_cards:
            try:
                data = _parse_event_card(card)
                if data and data["slug"] not in seen_slugs:
                    seen_slugs.add(data["slug"])
                    results.append(data)
            except Exception as e:
                logger.warning(f"Failed to parse MLH event card: {e}")
                continue

    logger.info(f"Successfully scraped {len(results)} MLH hackathons")
    return results


def _parse_event_card(card) -> dict | None:
    """Parse a single MLH event card element."""

    # Get the link - it could be the card itself or a child <a>
    if card.name == "a":
        link = card
    else:
        link = card.select_one("a[href]")

    href = ""
    if link:
        href = link.get("href", "")
        if href and not href.startswith("http"):
            href = f"https://mlh.io{href}"

    # Get all text content from the card
    full_text = card.get_text(" ", strip=True)
    if not full_text or len(full_text) < 5:
        return None

    # Extract title from h3, h4, or strong elements
    title_el = card.select_one("h3, h4, h2, .event-name, strong")
    if title_el:
        title = title_el.get_text(strip=True)
    else:
        # Try to extract title from the text
        # MLH format: "LocationNameDATELocationFormatType"
        title = _extract_title_from_text(full_text)

    if not title or len(title) < 3:
        return None

    # Extract date: look for patterns like "APR 24 - 26" or "MAY 08 - 14"
    date_match = re.search(
        r'([A-Z]{3})\s+(\d{1,2})\s*-\s*(\d{1,2})', full_text
    )
    start_date = None
    end_date = None
    current_year = datetime.now().year

    if date_match:
        month_str = date_match.group(1)
        start_day = date_match.group(2)
        end_day = date_match.group(3)
        start_date, end_date = _parse_month_range(
            month_str, start_day, end_day, current_year
        )
    else:
        # Try longer format: "MAY 08 - JUN 14"
        date_match2 = re.search(
            r'([A-Z]{3})\s+(\d{1,2})\s*-\s*([A-Z]{3})\s+(\d{1,2})', full_text
        )
        if date_match2:
            start_date, end_date = _parse_cross_month_range(
                date_match2.group(1), date_match2.group(2),
                date_match2.group(3), date_match2.group(4),
                current_year
            )

    if not start_date:
        start_date = datetime.now(tz=tz.utc)
        end_date = start_date

    # Location: look for city/state patterns
    location = ""
    is_virtual = False

    if "Digital" in full_text or "Virtual" in full_text or "Online" in full_text:
        is_virtual = True
        location = "Online"
    else:
        # Try to extract location: typically "City, State, Country"
        loc_match = re.search(
            r'([A-Z][a-zA-Z\s]+,\s*[A-Z][a-zA-Z\s]*(?:,\s*[A-Z]{2})?)',
            full_text
        )
        if loc_match:
            location = loc_match.group(1).strip()

    # Check format
    event_format = "virtual" if is_virtual else "in_person"
    if "Hybrid" in full_text:
        event_format = "hybrid"

    # Logo
    img_el = card.select_one("img")
    logo_url = ""
    if img_el:
        logo_url = img_el.get("src", "") or img_el.get("data-src", "")
        if logo_url and logo_url.startswith("//"):
            logo_url = f"https:{logo_url}"
        elif logo_url and not logo_url.startswith("http"):
            logo_url = f"https://mlh.io{logo_url}"

    slug = slugify(title)[:280]
    external_id = f"mlh-{slug}"

    return {
        "title": title,
        "slug": slug,
        "description": f"MLH hackathon: {title}. {location}",
        "short_description": f"{location}" if location else "MLH Hackathon",
        "organizer_name": "MLH",
        "website_url": href,
        "logo_url": logo_url,
        "format": event_format,
        "location": location,
        "start_date": start_date,
        "end_date": end_date,
        "status": "upcoming" if start_date > datetime.now(tz=tz.utc) else "ongoing",
        "source": "mlh",
        "external_id": external_id,
        "is_featured": False,
    }


def _extract_title_from_text(text: str) -> str:
    """Try to extract a hackathon title from combined card text."""
    # MLH cards often have the title between location and date
    # Look for known patterns
    parts = text.split("\n")
    for part in parts:
        part = part.strip()
        if len(part) > 3 and not re.match(r'^[A-Z]{3}\s+\d', part):
            return part
    return text[:100]


def _parse_month_range(
    month: str, start_day: str, end_day: str, year: int
) -> tuple[datetime, datetime]:
    """Parse 'APR 24 - 26' into start and end datetimes."""
    month_map = {
        "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
        "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12,
    }
    m = month_map.get(month.upper())
    if not m:
        now = datetime.now(tz=tz.utc)
        return now, now

    try:
        start = datetime(year, m, int(start_day), tzinfo=tz.utc)
        end = datetime(year, m, int(end_day), 23, 59, 59, tzinfo=tz.utc)
        return start, end
    except ValueError:
        now = datetime.now(tz=tz.utc)
        return now, now


def _parse_cross_month_range(
    m1: str, d1: str, m2: str, d2: str, year: int
) -> tuple[datetime, datetime]:
    """Parse 'MAY 28 - JUN 02' into start and end datetimes."""
    month_map = {
        "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
        "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12,
    }
    mon1 = month_map.get(m1.upper())
    mon2 = month_map.get(m2.upper())
    if not mon1 or not mon2:
        now = datetime.now(tz=tz.utc)
        return now, now

    try:
        start = datetime(year, mon1, int(d1), tzinfo=tz.utc)
        end = datetime(year, mon2, int(d2), 23, 59, 59, tzinfo=tz.utc)
        return start, end
    except ValueError:
        now = datetime.now(tz=tz.utc)
        return now, now
