import cv2
import numpy as np
from pathlib import Path
import json
import matplotlib.pyplot as plt

output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

annotation_path = Path("sample_annotations_week02.json")
records= json.loads(annotation_path.read_text(encoding="utf-8"))
record = records[2]  # Get the third record
annotations = record["objects"]

image = np.full((480, 640, 3), 255, dtype=np.uint8)

for obj in annotations:
    class_name = obj["class"]
    x1, y1, x2, y2 = obj["bbox"]

    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(
        image,
        class_name,
        (x1, y1 - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2,
    )

class_counts = {}

for record in records:
    for obj in record["objects"]:
        class_name = obj["class"]
        class_counts[class_name] = class_counts.get(class_name, 0) + 1

classes = list(class_counts.keys())
counts = list(class_counts.values())

plt.figure(figsize=(8, 4))
plt.bar(classes, counts)
plt.xlabel("Class")
plt.ylabel("Count")
plt.title("Object Counts")
plt.tight_layout()
plt.savefig(output_dir / "week03_class_counts.png")
plt.close()

print(image.shape)

output_path = output_dir / "week03_json_3boxes.jpg"
cv2.imwrite(str(output_path), image)
print(f"Saved image to {output_path}")
