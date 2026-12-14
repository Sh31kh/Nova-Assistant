import re
from urllib.parse import urlparse


def _normalise(value: str) -> str:
    """Normalise text for case-insensitive matching."""
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def find_matching_tabs(tabs: list[dict], target: str) -> list[dict]:
    """
    Find tabs matching a requested website or page title.

    Matches against:
    - Website domain
    - Page title
    - URL

    Returns the original tab dictionaries, preserving browser and tab IDs.
    """
    target = target.strip()

    if not target:
        return []

    normalised_target = _normalise(target)
    domain_target = target.casefold().removeprefix("www.").strip("/")

    matches = []

    for tab in tabs:
        url = tab.get("url", "")
        title = tab.get("title", "")

        host = urlparse(url).hostname or ""
        host = host.casefold().removeprefix("www.")

        normalised_title = _normalise(title)
        normalised_url = _normalise(url)

        domain_match = (
            host == domain_target
            or host.endswith("." + domain_target)
            or (
                "." not in domain_target
                and domain_target in host.split(".")
            )
        )

        title_match = normalised_target in normalised_title
        url_match = normalised_target in normalised_url

        if domain_match or title_match or url_match:
            matches.append(tab)

    return matches
