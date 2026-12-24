from playwright.sync_api import expect


def test_sign_in_and_out(person, site, check_page):
    expect(site.get_by_role("heading", name="Sign in")).to_be_visible()
    check_page("sign-in")

    site.get_by_label("Username").fill("sam")
    site.get_by_label("Password").fill("wrong")
    site.get_by_role("button", name="Sign in").click()
    expect(site.get_by_role("alert")).to_contain_text("Please enter a correct username")
    check_page("sign-in-error")

    # The keyboard alone is enough to get in.
    site.get_by_label("Username").fill("sam")
    site.get_by_label("Password").fill("a-long-test-password")
    site.keyboard.press("Enter")
    expect(site.get_by_role("heading", name="Home")).to_be_visible()
    expect(site.get_by_text("Sam Demo")).to_be_visible()
    check_page("home")

    site.get_by_role("button", name="Sign out").click()
    expect(site.get_by_role("heading", name="Sign in")).to_be_visible()
    site.goto(site.url.split("/sign-in")[0] + "/")
    expect(site.get_by_role("heading", name="Sign in")).to_be_visible()


def test_skip_link(person, site):
    # Tested on a page inside, because the sign-in page puts the cursor in the username box.
    site.get_by_label("Username").fill("sam")
    site.get_by_label("Password").fill("a-long-test-password")
    site.get_by_role("button", name="Sign in").click()
    expect(site.get_by_role("heading", name="Home")).to_be_visible()
    site.keyboard.press("Tab")
    skip = site.get_by_role("link", name="Skip to main content")
    expect(skip).to_be_focused()
    site.keyboard.press("Enter")
    expect(site.locator("main")).to_be_focused()
