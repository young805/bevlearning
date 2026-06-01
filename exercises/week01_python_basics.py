"""Week 01 practice: Python basics for traffic-scene data.

Run:
    python exercises/week01_python_basics.py
"""

from pathlib import Path


def summarize_counts(labels: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


def save_summary(counts: dict[str, int], output_path: Path) -> None:
    lines = ["class,count"]
    for class_name, count in sorted(counts.items()):
        lines.append(f"{class_name},{count}")
    output_path.write_text("\n".join(lines), encoding="utf-8")


def print_total_count(counts: dict[str, int]) -> None:
    total = sum(counts.values())
    print(f"Total objects: {total}")


def main() -> None:
    labels = [
        "car",
        "pedestrian",
        "car",
        "cyclist",
        "traffic_light",
        "car",
        "pedestrian",
        "bus",
        "truck",
        "motorcycle",
        "bus",
        "truck",
        "motorcycle",
    ]
    counts = summarize_counts(labels)
    for class_name, count in counts.items():
        print(f"{class_name}: {count}")
    print_total_count(counts)

    output_path = Path("traffic_class_counts_week01.csv")
    save_summary(counts, output_path)
    print(f"Saved summary to {output_path.resolve()}")
if __name__ == "__main__":
    main()

