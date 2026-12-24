# Security principles and threat model

This applies to every change. If a change adds a page, a role, a data type, an upload or a connection to another system, update this document in the same pull request.

## What we protect

| Asset | Worst outcome |
| --- | --- |
| Approved programme and module records | Students are taught, assessed or told something that was never approved. |
| Decisions and their history | Nobody can show who approved what, or a false approval stands. |
| Proposals in progress | Confidential plans, such as closures or partnerships, leak early. |
| Staff names, roles and comments | Personal data is exposed. |
| Accounts and secrets | An attacker acts as someone else. |

The system should not hold student personal data. A change that would alter that needs its own decision first.

## Rules

1. **Closed by default.** Every page needs sign-in unless it is on the short list in `tests/test_access.py`.
2. **Check permission on the server, for the specific record.** Hiding a button is not a permission check. Every new action gets a test that the wrong person is refused.
3. **Nobody approves their own proposal.** Enforce this on the server when approvals are built.
4. **History is append-only.** Decisions and approved versions are never edited or deleted through the application. Corrections are new entries.
5. **A decision and its record are saved together, or not at all.**
6. **Treat all input as hostile,** including uploads, imported files and text from other systems. Use Django's forms, database queries and automatic escaping, without bypassing them.
7. **No secrets in the repository.** Deployed settings come from the environment, and the system refuses to start if one is missing.
8. **No real data outside the live system.** Tests, demonstrations and screenshots use invented people and modules. Source paper forms stay out of this repository.
9. **Few dependencies, pinned.** Add one only when it clearly beats writing the code. `uv.lock` and the GitHub workflow fix exact versions.
10. **Errors reveal nothing.** People see a plain message, and details go to logs that never contain passwords or proposal text.

## Threat model

People we consider: a curious or mistaken member of staff, a member of staff acting badly, someone using a stolen account, an outside attacker, and a compromised software supplier.

Entry points today: the sign-in page, the signed-in pages, and the code and its dependencies.

| Threat | Defence | State |
| --- | --- | --- |
| A visitor opens a page without signing in | All pages closed by default, with a test that lists the exceptions | In place |
| A stolen or guessed password is used | Institution single sign-on with multi-factor authentication | **Missing** |
| Repeated password guessing | Limits on attempts, or no local passwords once single sign-on exists | **Missing** |
| A signed-in person reads or changes a record they should not | Permission checked for each record, with refusal tests | Due with the first record |
| Someone approves their own proposal, or outside their role | Separation enforced on the server | Due with approvals |
| Someone alters or denies a past decision | Append-only history, with the application's database account unable to change it | Due with approvals |
| Two people edit at once and one loses work | Detect that the record has changed before saving | Due with editing |
| Malicious text runs in a colleague's browser | Automatic escaping, plus a content policy that allows only this site's own files | In place |
| Another site triggers an action or frames a page | Django's request tokens, and framing refused | In place |
| A sign-in link sends someone to a fake site | Redirects to other sites refused, with a test | In place |
| Malicious SQL is sent through a form | Django's database queries, with no SQL built from text | Rule |
| A harmful file is uploaded | Allowed types and sizes, private storage, scanning | Due with uploads |
| Traffic is read or altered on the network | HTTPS only, secure cookies | In place in deployed settings |
| A dependency is compromised | Exact versions pinned | Partly: no automatic alerts yet |
| Harmful or faulty code is merged | The same checks on every pull request, and a person approves each merge | Partly: GitHub does not enforce it yet |
| Text in an issue, document or web page misleads Claude while it works | Claude treats such text as information, not instructions, and a person approves each merge | Rule |
| Data is lost or locked by ransomware | Separate backups, with restores tested | Due with hosting |
| Misuse goes unnoticed | Logs of sign-ins and refusals, with alerts | Due with hosting |

## Before real people or real data

All of these must be done:

- Single sign-on with multi-factor authentication, and local passwords removed.
- Role and record permissions, with refusal tests.
- Append-only decision history.
- Hosting approved by the institution, with backups, logging and alerts.
- A data protection impact assessment, or a recorded decision that none is needed.
- An independent security test.
- A published accessibility statement.
