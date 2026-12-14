from browser_matching import find_matching_tabs


TABS = [
    {
        "id": 1,
        "browser": "opera",
        "title": "Valorant Best Moments",
        "url": "https://www.youtube.com/watch?v=123",
    },
    {
        "id": 2,
        "browser": "chrome",
        "title": "Outdoor Boys",
        "url": "https://www.youtube.com/watch?v=456",
    },
    {
        "id": 3,
        "browser": "chrome",
        "title": "GitHub",
        "url": "https://github.com/",
    },
]


def test_matches_youtube_across_browsers():
    matches = find_matching_tabs(TABS, "YouTube")

    assert len(matches) == 2
    assert {tab["browser"] for tab in matches} == {"opera", "chrome"}


def test_matches_page_title():
    matches = find_matching_tabs(TABS, "Outdoor Boys")

    assert len(matches) == 1
    assert matches[0]["id"] == 2


def test_matches_domain():
    matches = find_matching_tabs(TABS, "github.com")

    assert len(matches) == 1
    assert matches[0]["id"] == 3


def test_no_matches():
    assert find_matching_tabs(TABS, "Netflix") == []


def test_empty_target():
    assert find_matching_tabs(TABS, "") == []
