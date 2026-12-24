import os
import re
from pathlib import Path

import pytest
from axe_playwright_python.sync_playwright import Axe

SCREENSHOTS = Path(__file__).parent.parent / ".verify"
WIDTHS = {"phone": 320, "desktop": 1280}

# Playwright's sync mode runs an event loop, which Django would otherwise refuse to query from.
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"


@pytest.fixture
def person(django_user_model):
    return django_user_model.objects.create_user(
        username="sam", password="a-long-test-password", first_name="Sam", last_name="Demo"
    )


@pytest.fixture
def site(live_server, page):
    """A real browser on a running copy of the site. Any browser error fails the test."""
    problems = []
    page.on("pageerror", lambda error: problems.append(str(error)))
    page.on("console", lambda m: problems.append(m.text) if m.type == "error" else None)
    page.on(
        "response",
        lambda r: problems.append(f"{r.status} {r.url}") if r.status >= 400 else None,
    )
    page.set_default_timeout(5000)
    page.goto(live_server.url)
    yield page
    assert problems == []


@pytest.fixture
def check_page(site):
    """Check the current page at phone and desktop widths, and keep a screenshot of each."""

    def check(name):
        assert re.fullmatch(r"[a-z0-9-]+", name)
        SCREENSHOTS.mkdir(exist_ok=True)
        for label, width in WIDTHS.items():
            site.set_viewport_size({"width": width, "height": 800})
            site.screenshot(path=SCREENSHOTS / f"{name}-{label}.png", full_page=True)
            overflow = site.evaluate("document.documentElement.scrollWidth - innerWidth")
            assert overflow <= 0, f"{name} scrolls sideways at {width}px"
            results = Axe().run(
                site,
                options={
                    "runOnly": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"],
                },
            )
            assert results.violations_count == 0, results.generate_report()

    return check
