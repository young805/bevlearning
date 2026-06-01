import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

class TinytrainDataset(Dataset):
    def __init__(self):
        self.data = torch.rand(20, 3, 224, 224)  # Simulate 20 images
        self.labels = torch.randint(0, 3, (20,))  # Simulate labels for 3 classes

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx], self.labels[idx]

dataset = TinytrainDataset()
loader = DataLoader(dataset, batch_size=4, shuffle=True)

# Define a simple model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(3 * 224 * 224, 128),
    nn.ReLU(),
    nn.Linear(128, 3)
)

# Define loss function and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(2):  # Minimal training for 2 epochs
    total_loss = 0.0
    for images, labels in loader:
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
# Training loop (minimal example)
    print(f"Epoch {epoch+1}, Loss: {total_loss/len(loader):.4f}")