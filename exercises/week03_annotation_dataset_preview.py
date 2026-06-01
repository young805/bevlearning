import json
from pathlib import Path
import torch
from torch.utils.data import Dataset, DataLoader

annotation_path = Path("sample_annotations_week02.json")
records = json.loads(annotation_path.read_text(encoding="utf-8"))


class MyDataset(Dataset):
    def __init__(self):
        self.records = records
        
    def __len__(self):
        return len(self.records)

    def __getitem__(self, idx):
        record = self.records[idx]

        image = torch.rand(3, 224, 224)  # Simulate an image tensor
        object = record["objects"] # List of objects in the image
        classes = [obj["class"] for obj in object]  # Extract class names
        boxes = torch.tensor([obj["bbox"] for obj in object], dtype=torch.float32)  # Extract bounding boxes as a tensor
        target_count=len(object)  # Number of objects in the image
        return image, object, classes, boxes, target_count
    
dataset = MyDataset()

image, object, classes, boxes, target_count = dataset[0]
print("Image shape:", image.shape)
print("Objects:", object)
print("Classes:", classes)
print("Boxes:", boxes)
print("Target count:", target_count)

loader = DataLoader(dataset, batch_size=1, shuffle=True)

for batch in loader:
    print(batch)
    break  # Just preview the first batch