import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from model import BrailleCNN

transform = transforms.Compose([
    transforms.Grayscale(),
    transforms.Resize((28, 28)),
    transforms.ToTensor()
])

dataset = datasets.ImageFolder("dataset/", transform=transform)
loader = torch.utils.data.DataLoader(dataset, batch_size=32, shuffle=True)

model = BrailleCNN()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

for epoch in range(10):
    for images, labels in loader:
        outputs = model(images)
        loss = criterion(outputs, labels)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch}, Loss: {loss.item()}")

torch.save(model.state_dict(), "model/braille_cnn.pth")