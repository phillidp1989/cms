# Working on this project

Read the principles that bear on the change before you start: `docs/PRODUCT.md`, `docs/DESIGN.md`, `docs/SECURITY.md`. They win over convenience. If a change needs to break one, say so in the pull request and change the document there.

- **Do not guess requirements.** `docs/PRODUCT.md` lists what is undecided. Ask about anything there, and add new unknowns to it.
- **Verify every change** with the `verify` skill before asking for review. A new behaviour gets a test that fails without it. A user journey is tested in the browser.
- **This repository may be public.** Never commit wording from the source paper forms, real people, real modules, or the institution's name. Invent sample data.
- **A person approves every merge.** Never merge, and never push to `main`.

## Commands

- `scripts/dev` runs the application with sample data.
- `scripts/verify` runs every check. `uv run pytest tests/test_sign_in.py` runs one file.
- `uv run ruff format . && uv run ruff check --fix .` tidies the code.
- `uv run manage.py makemigrations` records a database change.

## Conventions

- `config/settings.py` is for deployed systems and strict. `settings_local.py` loosens only what local work needs.
- Every page needs sign-in by default. Making one public means editing the list in `tests/test_access.py`, on purpose.
- The content policy blocks inline scripts and styles, and files from other sites. Put them in `static/`.
- `playwright` is pinned to match the browser in Claude's cloud environment. If the browser is missing there, compare the version with `ls /opt/pw-browsers`.
