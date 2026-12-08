"""Draw the profile header and contact buttons."""

from dataclasses import dataclass
from math import comb, sqrt
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets" / "intro"
STEPS = 6
# Each entry is the cumulative number of downward moves at that step.
SAMPLE = (0, 0, 1, 1, 2, 3, 3)

# Gmail artwork from Simple Icons, LinkedIn artwork from Devicon v2.18.0.
GMAIL = (
    '<path fill="#f6ab98" transform="translate(13 11) scale(.83)" '
    'd="M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91'
    'v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964'
    'L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z"/>'
)
LINKEDIN = (
    '<g transform="translate(13 11) scale(.15625)">'
    '<path fill="#0076b2" d="M116 3H12a8.91 8.91 0 00-9 8.8v104.42a8.91 8.91 0 009 8.78'
    'h104a8.93 8.93 0 009-8.81V11.77A8.93 8.93 0 00116 3z"/>'
    '<path fill="#fff" d="M21.06 48.73h18.11V107H21.06zm9.06-29a10.5 10.5 0 11-10.5 10.49'
    ' 10.5 10.5 0 0110.5-10.49M50.53 48.73h17.36v8h.24c2.42-4.58 8.32-9.41 17.13-9.41'
    'C103.6 47.28 107 59.35 107 75v32H88.89V78.65c0-6.75-.12-15.44-9.41-15.44'
    's-10.87 7.36-10.87 15V107H50.53z"/>'
    '</g>'
)


@dataclass(frozen=True)
class Palette:
    background: str
    field: str
    border: str
    text: str
    label: str
    plane: str
    fold: str
    grid: str
    node: str
    route: str
    route_outline: str


PALETTES = {
    "light": Palette(
        "#f0f4e8", "#e1ebd5", "#becdb8", "#16251e", "#3c5b4a",
        "#23463a", "#6a9075", "#6d8a7d", "#b1c7b2", "#d7ef9a", "#172c25",
    ),
    "dark": Palette(
        "#111e19", "#192e25", "#3b5547", "#f0f5e8", "#adceba",
        "#25463a", "#567760", "#6f8d80", "#adc7b5", "#d7ef9a", "#12241d",
    ),
}


def point(step: int, down: int) -> tuple[int, int]:
    offset = 2 * down - step
    return 462 + 45 * step - 5 * offset, 129 + 16 * offset


def coordinates(points: list[tuple[int, int]]) -> str:
    return " ".join(f"{x},{y}" for x, y in points)


def render(ink: Palette) -> str:
    start, top, bottom = point(0, 0), point(STEPS, 0), point(STEPS, STEPS)
    shadow = [(x + 12, y + 13) for x, y in (start, top, bottom)]
    mesh = []
    nodes = []
    points = [point(step, down) for step, down in enumerate(SAMPLE)]
    for step in range(STEPS + 1):
        for down in range(step + 1):
            x, y = point(step, down)
            radius = sqrt(comb(step, down) / 2**step) * 4.8
            nodes.append(f'    <circle cx="{x}" cy="{y}" r="{radius:.2f}"/>')
            if step < STEPS:
                a, b = point(step + 1, down), point(step + 1, down + 1)
                mesh.append(f"M{x},{y}L{a[0]},{a[1]} M{x},{y}L{b[0]},{b[1]}")

    node_marks = "\n".join(nodes)
    time_grid = " ".join(mesh)
    route = coordinates(points)
    end_x, end_y = points[-1]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="260" viewBox="0 0 800 260" role="img" aria-labelledby="title description">
  <title id="title">Assil Abderrezak</title>
  <desc id="description">A geometric diagram of a six-step random walk. A lime path makes one choice at each step. The smaller dots represent less probable outcomes.</desc>
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      .sample-route {{
        stroke-dasharray: 1;
        animation: trace-route 1.4s ease-out both;
      }}
      @keyframes trace-route {{
        from {{ stroke-dashoffset: 1; }}
        to {{ stroke-dashoffset: 0; }}
      }}
    }}
  </style>
  <defs>
    <clipPath id="card"><rect x="1" y="1" width="798" height="258" rx="12"/></clipPath>
  </defs>
  <rect x=".5" y=".5" width="799" height="259" rx="12" fill="{ink.background}" stroke="{ink.border}"/>
  <g clip-path="url(#card)">
    <path d="M633 0H800V260H495Z" fill="{ink.field}"/>
    <path d="M633 0 495 260" stroke="{ink.border}"/>
    <polygon points="{coordinates([start, bottom, shadow[2], shadow[0]])}" fill="{ink.fold}"/>
    <polygon points="{coordinates([top, bottom, shadow[2], shadow[1]])}" fill="{ink.fold}" stroke="{ink.plane}"/>
    <polygon points="{coordinates([start, top, bottom])}" fill="{ink.plane}"/>
    <path d="{time_grid}" fill="none" stroke="{ink.grid}" stroke-width="1"/>
    <g fill="{ink.node}">
{node_marks}
    </g>
    <polyline points="{route}" fill="none" stroke="{ink.route_outline}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>
    <polyline class="sample-route" pathLength="1" points="{route}" fill="none" stroke="{ink.route}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="{start[0]}" cy="{start[1]}" r="6" fill="{ink.plane}" stroke="{ink.route}" stroke-width="2"/>
    <path d="M{end_x} {end_y - 7}l7 7-7 7-7-7z" fill="{ink.route}" stroke="{ink.route_outline}" stroke-width="1.5"/>
  </g>
  <text x="42" y="56" fill="{ink.label}" font-family="Consolas, 'Liberation Mono', monospace" font-size="23" letter-spacing=".6">@YokaMakuto</text>
  <g fill="{ink.text}" font-family="Arial, 'Liberation Sans', sans-serif" font-size="88" font-weight="700" letter-spacing="-5">
    <text x="37" y="140">Assil</text>
    <text x="37" y="218">Abderrezak</text>
  </g>
  <text x="727" y="33" text-anchor="end" fill="{ink.label}" font-family="Consolas, 'Liberation Mono', monospace" font-size="17" letter-spacing=".7">SIX DECISIONS</text>
</svg>
"""


def render_button(label: str, width: int, logo: str, delay: int) -> str:
    arrow = width - 17
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="42" viewBox="0 0 {width} 42" role="img" aria-labelledby="title">
  <title id="title">{label}</title>
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      .accent {{
        stroke-dasharray: 1;
        animation: arrive .7s ease-out {delay}ms both;
      }}
      @keyframes arrive {{
        from {{ stroke-dashoffset: 1; }}
        to {{ stroke-dashoffset: 0; }}
      }}
    }}
  </style>
  <rect x=".5" y=".5" width="{width - 1}" height="41" rx="8" fill="#172521" stroke="#506858"/>
  {logo}
  <text x="42" y="26" fill="#f0f5e8" font-family="Arial, 'Liberation Sans', sans-serif" font-size="15" font-weight="700">{label}</text>
  <path d="M{arrow - 3} 24l6-6 m-5 0h5v5" fill="none" stroke="#adceba" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path class="accent" pathLength="1" d="M12 39H{width - 12}" fill="none" stroke="#9cb983" stroke-width="1" stroke-linecap="round"/>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme, palette in PALETTES.items():
        (ASSETS / f"intro-{theme}.svg").write_text(render(palette), encoding="utf-8", newline="\n")
    buttons = {
        "email": render_button("Email", 112, GMAIL, 700),
        "linkedin": render_button("LinkedIn", 128, LINKEDIN, 820),
    }
    for name, svg in buttons.items():
        (ASSETS / f"{name}-button.svg").write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
