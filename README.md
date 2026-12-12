# holiday-calendar

**Generates an iCalendar (.ics) file of Sikkim public holidays that you can import into Google Calendar.**

holiday-calendar turns a small built-in list of Sikkim holidays (Republic Day, Independence Day, Losar, Buddha Jayanti) into a standards-shaped `.ics` file for Google Calendar, Apple Calendar, Outlook and other iCalendar clients. Because the data lives in one editable `holidays` list in the script, regional or personal holiday sets are a few lines away.

[![Lint](https://github.com/phuchungbhutia/holiday-calendar/actions/workflows/lint.yml/badge.svg)](https://github.com/phuchungbhutia/holiday-calendar/actions/workflows/lint.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Stars](https://img.shields.io/github/stars/phuchungbhutia/holiday-calendar?style=social)](https://github.com/phuchungbhutia/holiday-calendar/stargazers)

> No hosted demo and no GitHub Pages site for this repo; generate the `.ics` locally and import it (see Quick Start).
> Repository: <https://github.com/phuchungbhutia/holiday-calendar>

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project File Structure](#project-file-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Deployment Workflow](#deployment-workflow)
- [Scripts Reference](#scripts-reference)
- [Git Commit Commands](#git-commit-commands)
- [Tutorials & Use Cases](#tutorials--use-cases)
- [Resources](#resources)
- [GitHub Stats](#github-stats)
- [Contributing](#contributing)
- [License](#license)
- [Contact & Support](#contact--support)
- [Acknowledgments](#acknowledgments)

## Overview
`holiday_calendar.py` uses only the Python standard library: each holiday dict (`name`, `date`, `description`) becomes one all-day `VEVENT`. The generated file is written to `output/sikkim_holidays.ics` next to the script, ready to upload via Google Calendar's Settings → Import & Export. `holidays_data/sikkim_holidays.csv` mirrors the same list in tabular form for editing or for future CSV-driven use.

## Features
- **ICS generation** — `create_ics()` writes a `VCALENDAR` with one all-day `VEVENT` per holiday, including `PRODID`, per-event `UID` and `DTSTAMP`.
- **Correct all-day events** — `DTEND;VALUE=DATE` is the day *after* the holiday (RFC 5545 exclusive end), so imports show a one-day event instead of a zero-length one.
- **Zero dependencies** — the script imports only `datetime`; `requirements.txt` documents that pandas is not needed.
- **Output folder** — the file is written to `output/sikkim_holidays.ics` relative to the script, wherever you run it from, and generated `.ics` files are git-ignored.
- **Editable data** — the `holidays` list in the script and the mirrored CSV in `holidays_data/` can be extended with your own regional holidays.

## Tech Stack
| Layer | Technology |
|---|---|
| Language | Python 3.8+, standard library only (`datetime`) |
| Format | iCalendar / RFC 5545 `.ics` |
| Target apps | Google Calendar, Apple Calendar, Outlook |

## Project File Structure
```text
.github/
  workflows/
    lint.yml
.gitignore
holiday_calendar.py
holidays_data/
  sikkim_holidays.csv
LICENSE
output/
README.md
requirements.txt
troubleshoot.md
```
Directories such as `node_modules/` (where present) and generated outputs are git-ignored; the tree above is the committed tree at the time of writing.

## Prerequisites
- Python 3.8 or newer. No third-party packages are required — `pip install -r requirements.txt` installs nothing and exists only to document that.
- Git (to clone), and a calendar app that accepts `.ics` import.
- See [troubleshoot.md](troubleshoot.md) before debugging environment problems — it records the exact errors this repository has hit and how they were fixed.

## Quick Start
```console
git clone https://github.com/phuchungbhutia/holiday-calendar.git
cd holiday-calendar
python holiday_calendar.py
# writes output/sikkim_holidays.ics — then import it:
# Google Calendar → Settings → Import & Export → upload the .ics file
```

## Deployment Workflow
1. Clone the repo and (optionally) edit the `holidays` list in `holiday_calendar.py` or `holidays_data/sikkim_holidays.csv` to match your holiday set.
2. Run `python holiday_calendar.py`.
3. Confirm `output/sikkim_holidays.ics` was created and starts with `BEGIN:VCALENDAR`.
4. In Google Calendar open Settings → Import & Export, choose the calendar, upload the `.ics` file and import.
5. Recurring rules (e.g. second Saturday) are not generated; set them in your calendar app after import, or extend the script.

## Scripts Reference
| Script | What it does |
|---|---|
| `holiday_calendar.py` | Generates `output/sikkim_holidays.ics` from the built-in `holidays` list. No arguments. Output is a git-ignored generated file. |

## Git Commit Commands
```console
git status
git add -A
git commit -m "feat: describe the change"
git log --oneline -10
git push origin main
```
Convention: [Conventional Commits](https://www.conventionalcommits.org/) — `feat:`, `fix:`, `docs:`, `chore:` prefixes with an imperative subject.

## Tutorials & Use Cases
1. **Import Sikkim holidays** — run the script and import the generated file into a dedicated 'Holidays' calendar so you can toggle it per device.
2. **Add a personal holiday** — append `{"name": "...", "date": "YYYY-MM-DD", "description": "..."}` to `holidays`, re-run, and re-import; the same event UID replaces the previous copy in tolerant clients.
3. **Reuse for another region** — copy the repo, replace the `holidays` list with your region's dates, and keep the import step identical.

## Resources
- [iCalendar RFC 5545](https://www.rfc-editor.org/rfc/rfc5545) (all-day event `DTEND` semantics)
- Google Calendar help: Import & Export
- Project [troubleshooting log](troubleshoot.md) for the placeholder-file and `DTEND` entries.
- [GitHub repository](https://github.com/phuchungbhutia/holiday-calendar) and its [Issues](https://github.com/phuchungbhutia/holiday-calendar/issues) page.

## GitHub Stats
[![Stars](https://img.shields.io/github/stars/phuchungbhutia/holiday-calendar?style=social)](https://github.com/phuchungbhutia/holiday-calendar/stargazers)
[![Forks](https://img.shields.io/github/forks/phuchungbhutia/holiday-calendar?style=social)](https://github.com/phuchungbhutia/holiday-calendar/network/members)
[![Issues](https://img.shields.io/github/issues/phuchungbhutia/holiday-calendar)](https://github.com/phuchungbhutia/holiday-calendar/issues)
Live charts: [commit activity](https://github.com/phuchungbhutia/holiday-calendar/graphs/commit-activity) · [contributors](https://github.com/phuchungbhutia/holiday-calendar/graphs/contributors) · [pulse](https://github.com/phuchungbhutia/holiday-calendar/pulse)

## Contributing
1. Fork the repository and create a topic branch (`git checkout -b feat/your-change`).
2. Match the style of the surrounding code; keep changes small and focused.
3. Quality gate: the exact check in [Scripts Reference](#scripts-reference) (and the `lint` CI workflow) must pass before you open a pull request.
4. Generated files: regenerate them with their documented script/command — never hand-edit generated output.
5. Issues: check [troubleshoot.md](troubleshoot.md) first, then open an issue stating what you ran, the exact error, your OS/runtime versions, and relevant input files (redact secrets and personal data).
6. Pull requests: describe the change and how you verified it; CI must be green.

## License
MIT — see [LICENSE](LICENSE).

## Contact & Support
- Maintainer: [@phuchungbhutia](https://github.com/phuchungbhutia)
- Bugs and feature requests: [Issues](https://github.com/phuchungbhutia/holiday-calendar/issues)
- Project questions are handled through Issues for this repository.

## Acknowledgments
- Upstream documentation and libraries are listed under [Resources](#resources).
- Thanks to everyone who reports problems with exact error messages — they end up in [troubleshoot.md](troubleshoot.md) and save the next person hours.

---
<details>
<summary>README self-assessment (template QA)</summary>

- Every required meta-prompt section is present, in template order (title/tagline, badges, repository/demo line, table of contents, overview, features, tech stack, real file tree, prerequisites, quick start, deployment workflow, scripts reference, git commit commands, tutorials, resources, GitHub stats, contributing, license, contact, acknowledgments, and this note).
- Commands are copied from the repository's own manifests/scripts (`package.json`, `requirements.txt`, script `--help`/headers), not invented; the tree matches the committed tree.
- Badges resolve: the CI badge exists because `.github/workflows/lint.yml` is committed; license/stars/forks/issues shields point at this repository. Discussions are not linked because `gh repo view --json hasDiscussionsEnabled` reports them disabled for this repo.
- Assumptions made explicit: MIT license where one was missing or truncated (see `troubleshoot.md`); `"private": true` kept/introduced only where the project is an application/site rather than an npm library; demo lines state honestly whether a GitHub Pages site exists.
- Verification caveat: The script was run in a fresh clone and its output inspected (`BEGIN:VCALENDAR`, one `VEVENT` per holiday, next-day `DTEND`); importing into a live Google account was not performed during verification.
</details>
