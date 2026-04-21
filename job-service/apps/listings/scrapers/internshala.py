"""
Internshala Internship Scraper
Scrapes internships from https://internshala.com/internships/
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone as tz
from django.utils.text import slugify
import logging
import re

logger = logging.getLogger(__name__)

INTERNSHALA_BASE = "https://internshala.com"
INTERNSHALA_URLS = [
    f"{INTERNSHALA_BASE}/internships/computer-science-internship",
    f"{INTERNSHALA_BASE}/internships/web-development-internship",
    f"{INTERNSHALA_BASE}/internships/python-django-internship",
    f"{INTERNSHALA_BASE}/internships/machine-learning-internship",
]
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}


def scrape_internshala_jobs() -> list[dict]:
    """
    Scrape internship listings from Internshala.

    Returns list of dicts matching the Job model fields.
    """
    results = []
    seen_ids = set()

    for url in INTERNSHALA_URLS:
        try:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Failed to fetch Internshala page {url}: {e}")
            continue

        soup = BeautifulSoup(response.text, "lxml")

        # Internshala uses .individual_internship or .internship_meta
        cards = soup.select(
            ".individual_internship, .internship_meta, "
            "[class*='individual_internship'], .internship-card"
        )

        if not cards:
            # Broader fallback
            cards = soup.select(".container-fluid .internship_list_container div[data-internship_id]")

        logger.info(f"Internshala {url}: found {len(cards)} cards")

        for card in cards:
            try:
                data = _parse_internshala_card(card)
                if data and data["external_id"] not in seen_ids:
                    seen_ids.add(data["external_id"])
                    results.append(data)
            except Exception as e:
                logger.warning(f"Failed to parse Internshala card: {e}")
                continue

    logger.info(f"Successfully scraped {len(results)} Internshala internships")
    return results


def _parse_internshala_card(card) -> dict | None:
    """Parse a single Internshala internship card."""

    # Internship ID from data attribute
    intern_id = card.get("data-internship_id", "")

    # Title
    title_el = card.select_one(
        ".company h3, .profile, a.view_detail_button h3, "
        "[class*='profile'], .heading_4_5"
    )
    title = title_el.get_text(strip=True) if title_el else ""
    if not title:
        return None

    # Company
    company_el = card.select_one(
        ".company_name, .company-name, a.link_display_like_text, "
        "[class*='company_name'], .heading_6"
    )
    company_name = company_el.get_text(strip=True) if company_el else "Unknown"

    # Location
    loc_el = card.select_one(
        "#location_names, .location_link, [class*='location'], .round_tabs"
    )
    location = loc_el.get_text(strip=True) if loc_el else ""
    is_remote = "work from home" in location.lower() or "remote" in location.lower()

    # Stipend / salary
    stipend_el = card.select_one(
        ".stipend, [class*='stipend'], .desktop-text .stipend"
    )
    stipend_text = stipend_el.get_text(strip=True) if stipend_el else ""
    salary_min, salary_max = _parse_stipend(stipend_text)

    # Duration
    duration_el = card.select_one("[class*='duration'], .other_detail_item_row")
    duration = ""
    if duration_el:
        duration = duration_el.get_text(strip=True)
        # Clean up
        duration = re.sub(r'\s+', ' ', duration).strip()

    # Link
    link_el = card.select_one("a.view_detail_button, a[href*='/internship/detail/']")
    apply_url = ""
    if link_el:
        href = link_el.get("href", "")
        apply_url = f"{INTERNSHALA_BASE}{href}" if not href.startswith("http") else href

    # Tags from skills
    tag_els = card.select(".round_tabs_container .round_tabs, .skill_tag")
    tags = [t.get_text(strip=True) for t in tag_els if t.get_text(strip=True)]
    # Filter out location from tags
    tags = [t for t in tags if t.lower() != location.lower()]

    slug_base = slugify(f"{company_name}-{title}")[:250]
    external_id = f"internshala-{intern_id or slug_base}"

    return {
        "title": title,
        "company_name": company_name,
        "company_logo": "",
        "description": f"Internship at {company_name}: {title}",
        "requirements": "",
        "responsibilities": "",
        "type": "internship",
        "experience_level": "entry",
        "location": location,
        "is_remote": is_remote,
        "salary_min": salary_min,
        "salary_max": salary_max,
        "salary_currency": "INR",
        "salary_period": "monthly",
        "tags": tags,
        "application_url": apply_url,
        "duration": duration,
        "source": "internshala",
        "external_id": external_id,
        "posted_at": datetime.now(tz=tz.utc),
    }


def _parse_stipend(text: str) -> tuple[float | None, float | None]:
    """Parse stipend text like '₹ 10,000 /month' or '₹ 5,000 - 10,000 /month'."""
    if not text:
        return None, None

    # Remove currency symbols and period text
    cleaned = text.replace("₹", "").replace(",", "").replace("/month", "").strip()

    # Try range: "5000 - 10000"
    m = re.search(r'(\d+)\s*[-–]\s*(\d+)', cleaned)
    if m:
        try:
            return float(m.group(1)), float(m.group(2))
        except ValueError:
            pass

    # Try single value
    m = re.search(r'(\d+)', cleaned)
    if m:
        try:
            val = float(m.group(1))
            return val, val
        except ValueError:
            pass

    return None, None
