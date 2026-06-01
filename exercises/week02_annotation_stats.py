"""Week 02 practice: read simple object annotations and compute statistics.

Run:
    python exercises/week02_annotation_stats.py
"""

import json
from pathlib import Path


SAMPLE_ANNOTATIONS = [
    {
        "image": "000001.jpg",
        "objects": [
            {"class": "car", "bbox": [120, 80, 260, 180]},
            {"class": "pedestrian", "bbox": [300, 90, 340, 210]},
        ],
    },
    {
        "image": "000002.jpg",
        "objects": [
            {"class": "car", "bbox": [50, 70, 190, 160]},
            {"class": "cyclist", "bbox": [220, 100, 280, 220]},
            {"class": "car", "bbox": [310, 85, 430, 170]},
        ],
    },
    {
        "image": "000003.jpg",
        "objects": [
            {"class": "bus", "bbox": [100, 60, 400, 200]},
            {"class": "truck", "bbox": [420, 80, 550, 190]},
            {"class": "motorcycle", "bbox": [600, 90, 680, 170]},
        ],
    },
    {
        "image": "000004.jpg",
        "objects": [
            {"class": "car", "bbox": [150, 100, 300, 200]},
            {"class": "pedestrian", "bbox": [350, 120, 400, 250]},
            {"class": "traffic_light", "bbox": [500, 50, 550, 150]},
        ],
    },
    {
        "image": "000005.jpg",
        "objects": [
            {"class": "bus", "bbox": [80, 70, 360, 220]},
            {"class": "motorcycle", "bbox": [410, 130, 470, 210]},
        ],
    },
]


def create_sample_file(path: Path) -> None:
    if not path.exists():
        path.write_text(
            json.dumps(SAMPLE_ANNOTATIONS, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )


def bbox_area(bbox: list[int]) -> int:
    x1, y1, x2, y2 = bbox
    return max(0, x2 - x1) * max(0, y2 - y1)

def compute_IoU(bbox1: list[int], bbox2: list[int]) -> float:
    ax1, ay1, ax2, ay2 = bbox1
    bx1, by1, bx2, by2 = bbox2
    inter_x1 = max(ax1, bx1)
    inter_y1 = max(ay1, by1)
    inter_x2 = min(ax2, bx2)
    inter_y2 = min(ay2, by2)
    inter_area = max(0, inter_x2 - inter_x1) * max(0, inter_y2 - inter_y1)
    area_a = bbox_area(bbox1)
    area_b = bbox_area(bbox2)
    union_area = area_a + area_b - inter_area
    return inter_area / union_area if union_area > 0 else 0.0

def summarize_annotations(path: Path) -> None:
    records = json.loads(path.read_text(encoding="utf-8"))
    class_counts: dict[str, int] = {}
    total_area = 0
    object_count = 0
    class_area_sums: dict[str, int] = {}
    largest_area = 0
    largest_object = None
    for record in records:
        for obj in record["objects"]:
            class_name = obj["class"]
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
            total_area += bbox_area(obj["bbox"])
            class_area_sums[class_name] = class_area_sums.get(class_name, 0) + bbox_area(obj["bbox"])
            object_count += 1
            if bbox_area(obj["bbox"]) > largest_area:
                largest_area = bbox_area(obj["bbox"])
                largest_object = {"class": class_name, 
                                  "bbox": obj["bbox"],
                                  "image": record["image"],
                                    "area": largest_area}
    print("Class counts:")
    for class_name, count in sorted(class_counts.items()):
        print(f"  {class_name}: {count}")

    print("Class area sums:")
    for class_name, area in sorted(class_area_sums.items()):
        print(f"  {class_name}: {area}")
        print(f"  {class_name} average area: {area / class_counts[class_name]:.1f}")

    average_area = total_area / object_count if object_count else 0
    print(f"Average bbox area: {average_area:.1f}")
    print(f"Largest bbox area: {largest_object['image']} {largest_object['class']}: {largest_object['area']}")


def main() -> None:
    annotation_path = Path("sample_annotations_week02.json")
    create_sample_file(annotation_path)
    summarize_annotations(annotation_path)
    box_a = [100, 100, 200, 200]
    box_b = [150, 150, 250, 250]
    box_c = [300, 300, 400, 400]

    print("IoU tests:")
    print(f"  box_a vs box_b: {compute_IoU(box_a, box_b):.4f}")
    print(f"  box_a vs box_c: {compute_IoU(box_a, box_c):.4f}")
    print(f"  box_a vs box_a: {compute_IoU(box_a, box_a):.4f}")

if __name__ == "__main__":
    main()
