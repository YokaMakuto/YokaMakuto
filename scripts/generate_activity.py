"""Render a dated 31-day chart from GitHub's public contribution calendar."""

import re
from datetime import date, timedelta
from html.parser import HTMLParser
from math import ceil
from pathlib import Path
from urllib.request import Request, urlopen


CALENDAR = "https://github.com/users/YokaMakuto/contributions"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "activity" / "daily-contributions.svg"
DAYS = 31


class ContributionCalendar(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.dates: dict[str, date] = {}
        self.labels: dict[str, str] = {}
        self.tooltip: str | None = None
        self.label: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        cell = attributes.get("id")
        day = attributes.get("data-date")
        if tag == "td" and cell and day and cell.startswith("contribution-day-"):
            self.dates[cell] = date.fromisoformat(day)
        elif tag == "tool-tip":
            self.tooltip = attributes.get("for")
            self.label = []

    def handle_data(self, data: str) -> None:
        if self.tooltip:
            self.label.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "tool-tip" and self.tooltip:
            self.labels[self.tooltip] = "".join(self.label).strip()
            self.tooltip = None

    def recent_days(self) -> list[tuple[date, int]]:
        if not self.dates:
            raise ValueError("GitHub's response did not contain a contribution calendar.")

        cells = {day: cell for cell, day in self.dates.items()}
        start = max(cells) - timedelta(days=DAYS - 1)
        days = []
        for offset in range(DAYS):
            day = start + timedelta(days=offset)
            label = self.labels.get(cells.get(day, ""), "")
            match = re.match(r"^(No|[0-9][0-9,]*) contributions? on\b", label)
            if not match:
                raise ValueError(f"Missing contribution count for {day.isoformat()}.")
            count = match[1]
            days.append((day, 0 if count == "No" else int(count.replace(",", ""))))
        return days


def render(days: list[tuple[date, int]]) -> str:
    left, right, top, bottom = 66, 750, 89, 208
    step = max(1, ceil(max(count for _, count in days) / 4))
    scale_max = step * 4
    points = [
        (left + (right - left) * index / (len(days) - 1), bottom - (bottom - top) * count / scale_max)
        for index, (_, count) in enumerate(days)
    ]
    line = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    area = f"M{left},{bottom} L{line} L{right},{bottom} Z"
    grid = []
    for index in range(5):
        y = bottom - (bottom - top) * index / 4
        grid.append(f'    <path d="M{left} {y:g}H{right}" stroke="#42554C"/>')
        grid.append(f'    <text x="50" y="{y + 5:g}" text-anchor="end">{step * index}</text>')
    grid_marks = "\n".join(grid)
    ticks = []
    for index, anchor in ((0, "start"), (10, "middle"), (20, "middle"), (30, "end")):
        day = days[index][0]
        ticks.append(f'    <text x="{points[index][0]:g}" y="237" text-anchor="{anchor}">{day:%b} {day.day}</text>')
    tick_labels = "\n".join(ticks)
    first, last = days[0][0], days[-1][0]
    peak = max(count for _, count in days)
    total = sum(count for _, count in days)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="259" viewBox="0 0 800 259" role="img" aria-labelledby="title description">
  <title id="title">Daily GitHub contributions</title>
  <desc id="description">{total} contributions between {first.isoformat()} and {last.isoformat()}. The busiest day had {peak} contributions.</desc>
  <rect x=".5" y=".5" width="799" height="258" rx="9" fill="#172521" stroke="#3C5045"/>
  <text x="49" y="51" fill="#F3F7EC" font-family="Arial, sans-serif" font-size="30" font-weight="700">Daily contributions</text>
  <text x="750" y="51" text-anchor="end" fill="#A6BCAB" font-family="Consolas, monospace" font-size="19">{DAYS} DAYS</text>
  <g fill="#B5C9BB" font-family="Consolas, monospace" font-size="18">
{grid_marks}
{tick_labels}
  </g>
  <path d="{area}" fill="#A5D17B" fill-opacity=".18"/>
  <polyline points="{line}" fill="none" stroke="#DDF2AA" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
</svg>
"""


def main() -> None:
    request = Request(CALENDAR, headers={"Accept-Language": "en-US", "User-Agent": "GitHub profile activity chart"})
    with urlopen(request, timeout=20) as response:
        calendar = ContributionCalendar()
        calendar.feed(response.read().decode("utf-8"))
    chart = render(calendar.recent_days())
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(chart, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
