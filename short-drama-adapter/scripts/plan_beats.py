from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Segment:
    start: int
    end: int
    label: str
    purpose: str


def clamp(value: int, low: int, high: int) -> int:
    return max(low, min(high, value))


def build_segments(episodes: int, free: int) -> list[Segment]:
    if episodes < 6:
        raise ValueError("episodes must be at least 6")

    free = clamp(free, 3, max(3, episodes - 1))
    first_paid = clamp(free, 6, min(10, episodes - 1))
    midpoint = clamp(max(first_paid + 1, round(episodes * 0.50)), 1, episodes)
    late_hook = clamp(max(midpoint + 1, round(episodes * 0.68)), 1, episodes)
    final_turn = clamp(max(late_hook + 1, round(episodes * 0.85)), 1, episodes)

    points = sorted(
        set(
            point
            for point in [1, 3, first_paid, midpoint, late_hook, final_turn, episodes]
            if 1 <= point <= episodes
        )
    )

    ranges: list[tuple[int, int]] = []
    cursor = 1
    for point in points[1:]:
        ranges.append((cursor, point))
        cursor = point + 1
    ranges = [(start, end) for start, end in ranges if start <= end]

    labels = [
        ("爆裂开篇", "present premise, conflict, power gap, and first hook"),
        ("免费卡点", "stack expectation and end on the first major unpaid cliff"),
        ("关系/身份升级", "expand antagonist pressure and reveal a partial secret"),
        ("中段大反转", "turn the protagonist from endurance to active counterattack"),
        ("后段付费钩子", "force a major choice, public exposure, or near-complete reveal"),
        ("终局清算", "pay off secrets, punish villains, and complete emotional justice"),
    ]

    segments: list[Segment] = []
    for idx, (start, end) in enumerate(ranges):
        label, purpose = labels[min(idx, len(labels) - 1)]
        segments.append(Segment(start, end, label, purpose))
    return segments


def main() -> None:
    parser = argparse.ArgumentParser(description="Draft short-drama episode beat segments.")
    parser.add_argument("--episodes", type=int, required=True, help="Total episode count.")
    parser.add_argument("--free", type=int, default=8, help="Free episodes before first paid checkpoint.")
    args = parser.parse_args()

    for segment in build_segments(args.episodes, args.free):
        print(f"{segment.start:02d}-{segment.end:02d} | {segment.label} | {segment.purpose}")


if __name__ == "__main__":
    main()
