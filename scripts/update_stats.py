"""Redraw assets/stats-*.svg from the public GitHub contributions calendar.

Usage: python scripts/update_stats.py [saved-calendar.html]
Exits with an error, leaving the old images alone, if the calendar can't be read.
"""
import re
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

USER = "umidjon006"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#0d1117", line="#30363d", ink="#f0f6fc", muted="#9198a1"),
    "light": dict(bg="#ffffff", line="#d1d9e0", ink="#1f2328", muted="#59636e"),
}


def load_calendar():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).read_text(encoding="utf-8")
    url = f"https://github.com/users/{USER}/contributions"
    request = urllib.request.Request(url, headers={"User-Agent": "profile-stats"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def parse(html):
    days = re.findall(r'data-date="([\d-]+)" id="([^"]+)"', html)
    tips = dict(re.findall(r'<tool-tip[^>]* for="([^"]+)"[^>]*>([^<]*)', html))
    counts = {}
    for day, cell in days:
        number = re.match(r"([\d,]+|No) contribution", tips.get(cell, ""))
        if not number:
            sys.exit(f"Calendar format changed: no count for {day}")
        value = number.group(1)
        counts[date.fromisoformat(day)] = 0 if value == "No" else int(value.replace(",", ""))
    if len(counts) < 300:
        sys.exit(f"Calendar format changed: only {len(counts)} days found")
    return counts


def longest_streak(counts):
    best = (0, None, None)
    run = 0
    for day in sorted(counts):
        run = run + 1 if counts[day] else 0
        if run > best[0]:
            best = (run, day - timedelta(days=run - 1), day)
    return best


def short(day):
    return f"{day:%b} {day.day}, {day.year}"


def days_label(number):
    return f"{number} day" if number == 1 else f"{number} days"


def draw(tiles, theme):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 170" role="img">',
        f"<title>{'; '.join(f'{label}: {value}' for label, value, _ in tiles)}</title>",
        f'<rect x=".5" y=".5" width="839" height="169" rx="10" fill="{theme["bg"]}" stroke="{theme["line"]}"/>',
        f'<g font-family="{FONT}" text-anchor="middle">',
    ]
    for i, (label, value, note) in enumerate(tiles):
        x = 140 + 280 * i
        if i:
            parts.append(f'<path d="M{280 * i} 34v102" stroke="{theme["line"]}"/>')
        parts += [
            f'<text x="{x}" y="50" font-size="17" fill="{theme["muted"]}">{label}</text>',
            f'<text x="{x}" y="100" font-size="42" font-weight="600" fill="{theme["ink"]}">{value}</text>',
            f'<text x="{x}" y="134" font-size="15" fill="{theme["muted"]}">{note}</text>',
        ]
    return "\n".join(parts + ["</g>", "</svg>", ""])


def main():
    counts = parse(load_calendar())
    streak, start, end = longest_streak(counts)
    tiles = [
        ("Contributions", f"{sum(counts.values()):,}", "last 12 months"),
        ("Longest streak", days_label(streak), f"from {short(start)}" if streak else "last 12 months"),
        ("Active days", str(sum(1 for n in counts.values() if n)), "last 12 months"),
    ]
    for name, theme in THEMES.items():
        (ASSETS / f"stats-{name}.svg").write_text(draw(tiles, theme), encoding="utf-8")
    print(tiles)


if __name__ == "__main__":
    main()
