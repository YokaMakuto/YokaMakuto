"""Solve two gridworlds and render their intended routes as theme-aware SVGs."""

import argparse
from dataclasses import dataclass
from math import fsum
from pathlib import Path
from typing import Iterator


Cell = tuple[int, int]
COLUMNS, ROWS = 27, 13
START, GOAL = (1, 8), (25, 8)
DISCOUNT = 0.98
STEP_REWARD, FAILURE_REWARD = -1, -45
# Clockwise from east. This order also breaks ties during policy extraction.
ACTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))
TOLERANCE = 1e-11
SLIP = 0.20
ASSETS = Path(__file__).resolve().parents[1] / "assets"


@dataclass(frozen=True)
class Region:
    left: int
    top: int
    right: int
    bottom: int

    def __contains__(self, cell: Cell) -> bool:
        x, y = cell
        return self.left <= x < self.right and self.top <= y < self.bottom


WALL = Region(7, 3, 20, 8)
FAILURE = Region(7, 9, 20, 12)
STATES = tuple(
    (x, y)
    for y in range(ROWS)
    for x in range(COLUMNS)
    if (x, y) not in WALL and (x, y) not in FAILURE and (x, y) != GOAL
)


def move(state: Cell, action: int) -> Cell:
    dx, dy = ACTIONS[action]
    destination = state[0] + dx, state[1] + dy
    x, y = destination
    if not (0 <= x < COLUMNS and 0 <= y < ROWS) or destination in WALL:
        return state
    return destination


def transitions(state: Cell, action: int, slip: float) -> Iterator[tuple[float, Cell, int]]:
    for offset, probability in ((0, 1 - slip), (-1, slip / 2), (1, slip / 2)):
        if probability:
            next_cell = move(state, (action + offset) % len(ACTIONS))
            reward = FAILURE_REWARD if next_cell in FAILURE else STEP_REWARD
            yield probability, next_cell, reward


def solve(slip: float) -> dict[Cell, int]:
    """Apply synchronous Bellman backups and extract a greedy policy."""
    values = dict.fromkeys(STATES, 0.0)
    model = {
        state: [
            tuple(transitions(state, action, slip)) for action in range(len(ACTIONS))
        ]
        for state in STATES
    }

    def action_values(state: Cell) -> list[float]:
        return [
            fsum(
                probability * (reward + DISCOUNT * values.get(next_cell, 0.0))
                for probability, next_cell, reward in outcomes
            )
            for outcomes in model[state]
        ]

    for _ in range(10_000):
        updated = {state: max(action_values(state)) for state in STATES}
        residual = max(abs(updated[state] - values[state]) for state in STATES)
        values = updated
        if residual < TOLERANCE:
            break
    else:
        raise RuntimeError(f"Value iteration did not converge at slip={slip}")

    policy = {}
    for state in STATES:
        scores = action_values(state)
        # Ignore numerical noise when two actions have the same value.
        policy[state] = max(range(len(ACTIONS)), key=lambda action: round(scores[action], 9))
    return policy


def intended_route(policy: dict[Cell, int]) -> list[Cell]:
    """Follow each chosen action's intended outcome without sampling slips."""
    route = [START]
    visited = {START}
    while route[-1] != GOAL:
        state = route[-1]
        next_cell = move(state, policy[state])
        if next_cell in visited or next_cell in FAILURE:
            raise ValueError(f"No successful intended route from {state}")
        visited.add(next_cell)
        route.append(next_cell)
    return route


@dataclass(frozen=True)
class Ink:
    paper: str
    text: str
    annotation: str
    grid: str
    wall: str
    failure: str
    hatch: str
    shortcut: str
    detour: str


THEMES = {
    "light": Ink(
        "#f7f4ea", "#192b28", "#485e56", "#d7dcd0", "#e0e5d9",
        "#f0e1d4", "#c6a38d", "#a43b21", "#205f52",
    ),
    "dark": Ink(
        "#172522", "#eff2e8", "#b2c5b9", "#30443d", "#2b4139",
        "#3e302a", "#85624e", "#ff9b76", "#a5dcc1",
    ),
}

ORIGIN_X, ORIGIN_Y = 49, 136
CELL_WIDTH, CELL_HEIGHT = 26, 23
PLOT_WIDTH, PLOT_HEIGHT = COLUMNS * CELL_WIDTH, ROWS * CELL_HEIGHT


def center(cell: Cell) -> tuple[float, float]:
    x, y = cell
    return ORIGIN_X + (x + 0.5) * CELL_WIDTH, ORIGIN_Y + (y + 0.5) * CELL_HEIGHT


def region_rect(region: Region) -> str:
    x = ORIGIN_X + region.left * CELL_WIDTH
    y = ORIGIN_Y + region.top * CELL_HEIGHT
    width = (region.right - region.left) * CELL_WIDTH
    height = (region.bottom - region.top) * CELL_HEIGHT
    return f'x="{x}" y="{y}" width="{width}" height="{height}"'


def route_points(route: list[Cell]) -> str:
    return " ".join(f"{x:g},{y:g}" for x, y in map(center, route))


def render(ink: Ink, shortcut: list[Cell], detour: list[Cell]) -> str:
    start_x, route_y = center(START)
    goal_x, _ = center(GOAL)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="510" viewBox="0 0 800 510" role="img" aria-labelledby="title description">
  <title id="title">The cost of a shortcut</title>
  <desc id="description">The dashed route under the wall takes {len(shortcut) - 1} intended moves with no action slip. With {SLIP:.0%} sideways slip, the solid route goes around the wall in {len(detour) - 1} intended moves, away from the hatched failure zone.</desc>
  <defs>
    <pattern id="grid" width="{CELL_WIDTH}" height="{CELL_HEIGHT}" patternUnits="userSpaceOnUse" x="{ORIGIN_X}" y="{ORIGIN_Y}">
      <path d="M{CELL_WIDTH} 0H0V{CELL_HEIGHT}" fill="none" stroke="{ink.grid}" stroke-width="1.5"/>
    </pattern>
    <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse">
      <path d="M-2 2L2-2 M0 8L8 0 M6 10L10 6" fill="none" stroke="{ink.hatch}" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="800" height="510" rx="6" fill="{ink.paper}"/>
  <text x="49" y="48" fill="{ink.annotation}" font-family="Consolas, 'Liberation Mono', monospace" font-size="23" letter-spacing="1.5">VALUE ITERATION</text>
  <text x="47" y="106" fill="{ink.text}" font-family="Georgia, 'Times New Roman', serif" font-size="61" letter-spacing="-2.4">The cost of a shortcut</text>
  <rect x="{ORIGIN_X}" y="{ORIGIN_Y}" width="{PLOT_WIDTH}" height="{PLOT_HEIGHT}" fill="url(#grid)" stroke="{ink.grid}"/>
  <rect {region_rect(WALL)} fill="{ink.wall}" stroke="{ink.grid}"/>
  <rect {region_rect(FAILURE)} fill="{ink.failure}"/>
  <rect {region_rect(FAILURE)} fill="url(#hatch)" stroke="{ink.hatch}"/>
  <rect x="287" y="360" width="226" height="34" rx="2" fill="{ink.failure}"/>
  <g fill="{ink.annotation}" font-family="Consolas, 'Liberation Mono', monospace" font-size="25" letter-spacing=".8" text-anchor="middle">
    <text x="400" y="269">WALL</text>
    <text x="400" y="384">FAILURE ZONE</text>
    <text x="{start_x:g}" y="372">START</text>
    <text x="{goal_x:g}" y="372">GOAL</text>
  </g>
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="{route_points(shortcut)}" stroke="{ink.shortcut}" stroke-width="4" stroke-dasharray="8 8"/>
    <polyline points="{route_points(detour)}" stroke="{ink.detour}" stroke-width="4.5"/>
  </g>
  <circle cx="{start_x:g}" cy="{route_y:g}" r="7" fill="{ink.paper}" stroke="{ink.text}" stroke-width="2.5"/>
  <path d="M{goal_x:g} {route_y - 8:g}l8 8-8 8-8-8z" fill="{ink.text}"/>
  <g font-family="Consolas, 'Liberation Mono', monospace" font-size="28">
    <path d="M51 472h35" stroke="{ink.shortcut}" stroke-width="4" stroke-dasharray="6 6" stroke-linecap="round"/>
    <text x="101" y="481" fill="{ink.text}">0% slip</text>
    <path d="M375 472h35" stroke="{ink.detour}" stroke-width="4.5" stroke-linecap="round"/>
    <text x="425" y="481" fill="{ink.text}">{SLIP:.0%} sideways slip</text>
  </g>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed SVGs without writing.")
    args = parser.parse_args()
    shortcut = intended_route(solve(0.0))
    detour = intended_route(solve(SLIP))
    if not args.check:
        ASSETS.mkdir(exist_ok=True)

    stale = []
    for theme, ink in THEMES.items():
        target = ASSETS / f"shortcut-{theme}.svg"
        svg = render(ink, shortcut, detour)
        if not args.check:
            target.write_text(svg, encoding="utf-8", newline="\n")
        elif not target.is_file() or target.read_text(encoding="utf-8") != svg:
            stale.append(target.name)
    if stale:
        parser.exit(1, f"Regenerate these SVGs: {', '.join(stale)}\n")

    print(f"Intended moves: no slip {len(shortcut) - 1}, {SLIP:.0%} slip {len(detour) - 1}")


if __name__ == "__main__":
    main()
