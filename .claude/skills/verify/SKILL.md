---
name: verify
description: Prove a change to the Curriculum Management System works end to end in a real browser. Use before asking for review, and after any change to pages, forms, permissions or data.
---

# Verify a change

1. **Run the checks.** `scripts/verify` starts the database, then runs the code, settings and database checks and all tests, including the real-browser ones. While fixing a failure, rerun only that test, then run the whole script once at the end.

2. **Look at the pages.** The browser tests save a phone and a desktop screenshot of each page to `.verify/`. Open the ones your change affects and compare them with `docs/DESIGN.md`. Tests do not notice bad spacing or confusing wording.

3. **Use the change as a person would.** Start `scripts/dev` in the background, sign in with the account it prints, and drive the changed journey with Playwright from start to finish. Then try to break it:
   - leave answers empty, enter too much, and go back halfway
   - use only the keyboard
   - try it signed out, and as someone who should be refused, by requesting the address directly

   Stop the server afterwards.

4. **Keep what you learned.** Turn the journey, and anything that broke, into a test. Use the `site` fixture, which fails on any browser error, and call `check_page("name")` on each new page or state to check accessibility and layout.

5. **Report honestly.** In the pull request, say what you tried and saw, add a screenshot if a page changed, and list anything you could not check.

If a check looks wrong, fix its cause. Never skip, loosen or delete a test to get a pass. If this recipe is out of date, correct it in the same pull request.
