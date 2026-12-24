# Curriculum Management System

A system for proposing, approving and recording changes to programmes and modules at a higher education institution.

It is at the foundation stage: you can sign in, and there is nothing else to use yet. It is not ready for real data or real users. [docs/SECURITY.md](docs/SECURITY.md) lists what must come first.

## Principles

- [Product](docs/PRODUCT.md): what the system is for, how it should behave, and what is still undecided.
- [Design](docs/DESIGN.md): how it should look, read and work for everyone.
- [Security](docs/SECURITY.md): what it protects, the threat model, and the rules every change follows.

## Run it

You need [uv](https://docs.astral.sh/uv/) and either Docker or PostgreSQL.

```sh
scripts/dev       # http://127.0.0.1:8000, with a sample account printed in the terminal
scripts/verify    # every check, including the real-browser tests
```

The first time, run `uv run playwright install chromium` to get the test browser. Claude's cloud environment already has it.

## What it is built with

| Choice | Why |
| --- | --- |
| Python and Django 5.2 | Sign-in, permissions, forms, database changes and protection against common web attacks come built in, which suits a system made mostly of forms, records and approvals. This version gets security fixes until April 2028. Version 6.2, due in April 2027, is the next one to move to. |
| PostgreSQL | Curriculum records are closely related to each other, and the database itself can enforce rules about them. |
| Pages built on the server | Fewer moving parts to secure and maintain than a separate browser application. JavaScript is added only where a page needs it. |
| Playwright and axe | Every change is tried in a real browser and checked for accessibility problems that software can detect. |

Hosting has not been chosen, so there is no deployment setup.
