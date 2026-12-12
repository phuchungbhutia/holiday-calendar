# Troubleshooting — holiday-calendar

Every problem hit while building/running holiday-calendar, with cause and the fix that shipped (or, where marked OPEN, the known blocker that remains). Read this before debugging — most traps are environment-specific and repeat.

## 1. 3. Build & typecheck
### 3.1 Committed output files were 2-byte CRLF placeholders, and the script wrote to the working directory, not `output/`
- **Problem:** `holidays_data/sikkim_holidays.csv` and `output/sikkim_holidays.ics` each contained only `\r\n`, while the README promised the ICS would appear in `output/`. Running the script actually created `sikkim_holidays.ics` in whatever directory you ran it from.
- **Cause:** Placeholder files were committed instead of generated content, and the default output path was a bare filename.
- **Fix:** CSV populated from the script's own holiday list; script now writes to `output/sikkim_holidays.ics` beside itself (creating the folder), and generated `.ics` files are git-ignored instead of tracked placeholders.

### 3.2 All-day events imported as zero-length: `DTEND` equalled `DTSTART`
- **Problem:** Each event had `DTSTART;VALUE=DATE:20240126` and `DTEND;VALUE=DATE:20240126`. For DATE values RFC 5545 treats `DTEND` as exclusive, so the event spans no time and some importers drop or mis-display it. The calendar also lacked `PRODID`, `UID` and `DTSTAMP`, which strict importers expect.
- **Cause:** Same-day start/end used by analogy with datetimes, and a minimal header copied from a snippet.
- **Fix:** `DTEND` is now the following day; header includes `PRODID`, and every event gets a stable `UID` (`<name>-<date>@holiday-calendar`) plus a UTC `DTSTAMP`.

## 2. 2. Dependencies
### 2.1 `requirements.txt` pinned `pandas==2.1.0` for code that never imports it
- **Problem:** Fresh installs dragged in a heavy, exactly-pinned package (with no wheels for newer Pythons) even though `holiday_calendar.py` imports only `datetime`. On current Python versions the pin can fail resolution for no benefit.
- **Cause:** An aspirational 'optional pandas' note was committed as a hard `==` pin.
- **Fix:** `requirements.txt` is now comment-only (standard library only), so `pip install -r requirements.txt` succeeds instantly on any supported Python.

## 3. 7. Publishing & repo
### 7.1 Wrong active `gh` account on a multi-account machine
- **Problem:** `gh auth status` showed the owner account `phuchungbhutia` with `Active account: false` (another account was active), so pushes could have gone to the wrong identity or failed with 403.
- **Cause:** This machine has more than one logged-in GitHub account; `gh` only uses the active one.
- **Fix:** `gh auth switch --user phuchungbhutia`, then confirm with `gh auth status` (owner = Active: true) and `gh api user --jq .login` before any push.

---
*Last updated 2026-12-12 alongside the repository audit/fix pass (manifests, license, CI lint, templated README, fresh-clone verification). Add an entry whenever a problem costs more than 15 minutes to diagnose.*
