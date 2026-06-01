import torch
from torch.utils.data import Dataset, DataLoader

class MyDataset(Dataset):
    def __init__(self):
        self.images = torch.rand(10, 3, 224, 224)
        self.labels = torch.tensor([0, 1, 1, 2, 0, 1, 0, 2, 1, 0])

    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        image = self.images[idx]
        label = self.labels[idx]
        return image, label
    

dataset = MyDataset()
loader = DataLoader(dataset, batch_size=4, shuffle=True)


for batch_images, batch_labels in loader:
    print("Batch images shape:", batch_images.shape)
    print("Batch labels :", batch_labels)
    break  # Just preview the first batch