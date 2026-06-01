import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

torch.manual_seed(42)

class MyDataset(Dataset):
    def __init__(self):
        self.images = torch.rand(20, 3, 224, 224)
        self.labels = torch.randint( 0 , 3 , (20,))


    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        image = self.images[idx]
        label = self.labels[idx]
        return image, label


dataset = MyDataset()
loader = DataLoader(dataset=dataset, batch_size=4, shuffle=True)

model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(3 * 224 * 224, 3)
)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(3):  # Minimal training for 3 epochs
    total_loss = 0.0
    for images, labels in loader:
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    print(f"Epoch {epoch+1}, Loss: {total_loss/len(loader):.4f}")