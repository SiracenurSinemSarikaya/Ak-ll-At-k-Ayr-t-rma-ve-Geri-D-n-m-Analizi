
import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms, models
from sklearn.metrics import classification_report, confusion_matrix


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


data_path = "data/dataset-resized"


transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


dataset = datasets.ImageFolder(
    root=data_path,
    transform=transform
)

print("Sınıflar:", dataset.classes)
print("Toplam fotoğraf:", len(dataset))


train_size = int(0.8 * len(dataset))
test_size = len(dataset) - train_size

train_data, test_data = random_split(
    dataset,
    [train_size, test_size]
)

train_loader = DataLoader(
    train_data,
    batch_size=16,
    shuffle=True,
    num_workers=0
)

test_loader = DataLoader(
    test_data,
    batch_size=16,
    shuffle=False,
    num_workers=0
)


weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)


for param in model.parameters():
    param.requires_grad = False

model.fc = nn.Linear(
    model.fc.in_features,
    len(dataset.classes)
)

model = model.to(device)


criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(
    model.fc.parameters(),
    lr=0.001
)


epochs = 10

for epoch in range(epochs):

    model.train()
    total_loss = 0

    for images, labels in train_loader:

        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)
        loss = criterion(outputs, labels)

        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    print(
        f"Epoch [{epoch + 1}/{epochs}] "
        f"Loss: {average_loss:.4f}"
    )


model.eval()
correct = 0
total = 0

with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(device)
        labels = labels.to(device)

        outputs = model(images)
        _, predicted = torch.max(outputs, 1)

        total += labels.size(0)
        correct += (predicted == labels).sum().item()

accuracy = 100 * correct / total

print(f"Test doğruluğu: %{accuracy:.2f}")


os.makedirs("models", exist_ok=True)

torch.save({
    "model_state_dict": model.state_dict(),
    "classes": dataset.classes
}, "models/atik_modeli.pth")

print("Model başarıyla kaydedildi!")

# 13. Detaylı başarı değerlendirmesi

model.eval()

gercek_etiketler = []
tahmin_etiketleri = []

with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(device)

        outputs = model(images)
        _, predicted = torch.max(outputs, 1)

        gercek_etiketler.extend(labels.numpy())
        tahmin_etiketleri.extend(predicted.cpu().numpy())

print("\n--- SINIFLANDIRMA RAPORU ---")

print(classification_report(
    gercek_etiketler,
    tahmin_etiketleri,
    target_names=dataset.classes,
    zero_division=0
))

print("\n--- KARIŞIKLIK MATRİSİ ---")

print(confusion_matrix(
    gercek_etiketler,
    tahmin_etiketleri
))
