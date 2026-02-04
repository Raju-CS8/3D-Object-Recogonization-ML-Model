import torch
from datasets.modelnet40 import ModelNet40
from models.dgcnn import DGCNN

device = torch.device("cpu")

# ===== DATA =====
train_set = ModelNet40(train=True)
test_set  = ModelNet40(train=False)

train_loader = torch.utils.data.DataLoader(
    train_set, batch_size=4, shuffle=True, num_workers=0)

test_loader = torch.utils.data.DataLoader(
    test_set, batch_size=4, num_workers=0)

# ===== MODEL =====
model = DGCNN(num_classes=40)

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
criterion = torch.nn.CrossEntropyLoss()

EPOCHS = 10


# ===== TRAIN LOOP =====
for epoch in range(EPOCHS):

    model.train()
    total_loss = 0

    for points, labels in train_loader:

        points = points.permute(0, 2, 1)

        outputs = model(points)
        loss = criterion(outputs, labels)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1} | Loss: {total_loss:.3f}")



# ===== TEST =====
model.eval()
correct = 0
total = 0

with torch.no_grad():
    for points, labels in test_loader:

        points = points.permute(0, 2, 1)

        outputs = model(points)
        pred = outputs.argmax(dim=1)

        correct += (pred == labels).sum().item()
        total += labels.size(0)

print("Test Accuracy:", round(correct/total*100, 2), "%")

torch.save(model.state_dict(), "weights/best_model.pth")
print("Model Saved!")
