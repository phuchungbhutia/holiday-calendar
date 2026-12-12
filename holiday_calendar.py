import datetime
import os

# Holiday Data for Sikkim (Example)
holidays = [
    {"name": "Republic Day", "date": "2024-01-26", "description": "National holiday in India"},
    {"name": "Independence Day", "date": "2024-08-15", "description": "National holiday in India"},
    {"name": "Losar", "date": "2024-03-21", "description": "Tibetan New Year - Sikkim"},
    {"name": "Buddha Jayanti", "date": "2024-05-05", "description": "Buddha birthday"},
]

def _default_output():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "sikkim_holidays.ics")

def create_ics(holidays, filename=None):
    """Generate an ICS file with holiday data (written to output/ by default)."""
    if filename is None:
        filename = _default_output()
    parent = os.path.dirname(os.path.abspath(filename))
    if parent:
        os.makedirs(parent, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    with open(filename, "w", encoding="utf-8", newline="
") as file:
        file.write("BEGIN:VCALENDAR
")
        file.write("VERSION:2.0
")
        file.write("PRODID:-//holiday-calendar//EN
")
        file.write("CALSCALE:GREGORIAN
")
        file.write("METHOD:PUBLISH
")
        for holiday in holidays:
            name = holiday["name"]
            date = holiday["date"]
            description = holiday["description"]
            start = datetime.date.fromisoformat(date)
            end = start + datetime.timedelta(days=1)  # DTEND is exclusive for DATE values (RFC 5545)
            start_date = start.strftime("%Y%m%d")
            end_date = end.strftime("%Y%m%d")
            uid = name.lower().replace(" ", "-") + "-" + start_date + "@holiday-calendar"
            file.write("BEGIN:VEVENT
")
            file.write(f"UID:{uid}
")
            file.write(f"DTSTAMP:{stamp}
")
            file.write(f"SUMMARY:{name}
")
            file.write(f"DTSTART;VALUE=DATE:{start_date}
")
            file.write(f"DTEND;VALUE=DATE:{end_date}
")
            file.write(f"DESCRIPTION:{description}
")
            file.write("END:VEVENT
")
        file.write("END:VCALENDAR
")
    print(f"ICS file '{filename}' created successfully!")

if __name__ == "__main__":
    create_ics(holidays)
