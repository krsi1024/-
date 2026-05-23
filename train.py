import os
import random
import torch
import torchvision
from torchvision import datasets, models, transforms
from torch.utils.data import DataLoader, random_split
import torch.nn as nn
import torch.optim as optim
from PIL import Image
import numpy as np

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)

data_transforms = {
    'train': transforms.Compose([
        transforms.Resize(288),
        transforms.RandomCrop(224),
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(p=0.2),
        transforms.RandomRotation(20),
        transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.3, hue=0.1),
        transforms.RandomAffine(degrees=0, translate=(0.1, 0.1), scale=(0.85, 1.15)),
        transforms.RandomGrayscale(p=0.1),
        transforms.GaussianBlur(kernel_size=3, sigma=(0.1, 2.0)),
        transforms.ToTensor(),
        transforms.RandomErasing(p=0.3, scale=(0.02, 0.2)),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    'val': transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
}

data_dir = 'data/train/zhoushan'
full_dataset = datasets.ImageFolder(root=data_dir)

num_classes = len(full_dataset.classes)
print(f"Detected {num_classes} classes: {full_dataset.classes}")

train_size = int(0.8 * len(full_dataset))
val_size = len(full_dataset) - train_size
torch.manual_seed(42)
train_subset, val_subset = random_split(full_dataset, [train_size, val_size])


class TransformSubset(torch.utils.data.Dataset):
    def __init__(self, subset, transform):
        self.subset = subset
        self.transform = transform
    def __len__(self):
        return len(self.subset)
    def __getitem__(self, idx):
        img, label = self.subset[idx]
        if self.transform:
            img = self.transform(img)
        return img, label


class CutMixCollator:
    def __init__(self, alpha=1.0, prob=0.5):
        self.alpha = alpha
        self.prob = prob

    def __call__(self, batch):
        images, labels = zip(*batch)
        images = torch.stack(images)
        labels = torch.tensor(labels)
        if random.random() < self.prob:
            lam = np.random.beta(self.alpha, self.alpha)
            batch_size = images.size(0)
            indices = torch.randperm(batch_size)
            _, _, h, w = images.shape
            cx = np.random.uniform(0, w)
            cy = np.random.uniform(0, h)
            rw = w * np.sqrt(1 - lam) / 2
            rh = h * np.sqrt(1 - lam) / 2
            x1 = int(max(cx - rw, 0))
            x2 = int(min(cx + rw, w))
            y1 = int(max(cy - rh, 0))
            y2 = int(min(cy + rh, h))
            images[:, :, y1:y2, x1:x2] = images[indices, :, y1:y2, x1:x2]
            lam = 1 - (y2 - y1) * (x2 - x1) / (h * w)
            return images, labels, labels[indices], lam
        return images, labels, labels, 1.0


train_dataset = TransformSubset(train_subset, data_transforms['train'])
val_dataset = TransformSubset(val_subset, data_transforms['val'])

cutmix_collator = CutMixCollator(alpha=1.0, prob=0.5)
train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True, num_workers=0, pin_memory=True, collate_fn=cutmix_collator)
val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False, num_workers=0, pin_memory=True)

model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)

for param in model.parameters():
    param.requires_grad = True

model.fc = nn.Sequential(
    nn.Dropout(0.4),
    nn.Linear(2048, 512),
    nn.ReLU(inplace=True),
    nn.Dropout(0.2),
    nn.Linear(512, num_classes)
)
model = model.to(device)

criterion = nn.CrossEntropyLoss(label_smoothing=0.1)

early_params = []
layer3_params = []
layer4_params = []
fc_params = []
for name, param in model.named_parameters():
    if "fc" in name:
        fc_params.append(param)
    elif "layer4" in name:
        layer4_params.append(param)
    elif "layer3" in name:
        layer3_params.append(param)
    else:
        early_params.append(param)

optimizer = optim.AdamW([
    {'params': early_params, 'lr': 2e-6},
    {'params': layer3_params, 'lr': 1e-5},
    {'params': layer4_params, 'lr': 5e-5},
    {'params': fc_params, 'lr': 5e-4},
], weight_decay=1e-3)

num_epochs = 80
scheduler = optim.lr_scheduler.OneCycleLR(
    optimizer,
    max_lr=[2e-5, 1e-4, 5e-4, 5e-3],
    epochs=num_epochs,
    steps_per_epoch=len(train_loader),
    pct_start=0.1,
    anneal_strategy='cos'
)

best_acc = 0.0
patience = 15
patience_counter = 0

for epoch in range(num_epochs):
    model.train()
    train_loss = 0.0
    torch.cuda.empty_cache()

    for images, labels_a, labels_b, lam in train_loader:
        images = images.to(device)
        labels_a = labels_a.to(device)
        labels_b = labels_b.to(device)
        outputs = model(images)
        loss = lam * criterion(outputs, labels_a) + (1 - lam) * criterion(outputs, labels_b)

        optimizer.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()
        scheduler.step()

        train_loss += loss.item()

    print(f"Epoch [{epoch + 1}/{num_epochs}], Train Loss: {train_loss / len(train_loader):.4f}")

    model.eval()
    val_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in val_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs, labels)
            val_loss += loss.item()

            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    accuracy = 100 * correct / total
    print(f"Validation Loss: {val_loss / len(val_loader):.4f}, Accuracy: {accuracy:.2f}%")

    if accuracy > best_acc:
        best_acc = accuracy
        patience_counter = 0
        torch.save(model.state_dict(), 'pth/zhoushan/best_model.pth')
        print(f"Best model saved. (Acc: {best_acc:.2f}%)")
    else:
        patience_counter += 1
        if patience_counter >= patience:
            print("Early stopping triggered!")
            break

print(f"\nBest Validation Accuracy: {best_acc:.2f}%")
torch.save(model.state_dict(), 'pth/zhoushan/final_model.pth')
print("Final model saved.")


def predict_image(image_path):
    model.eval()
    image = Image.open(image_path)
    image = data_transforms['val'](image).unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(image)
        _, predicted_class = torch.max(output, 1)
    return full_dataset.classes[predicted_class.item()]


test_image_path = 'data/test/zhoushan/daishan_island/daishan_island_001.jpeg'
predicted_class = predict_image(test_image_path)
print(f"Predicted class: {predicted_class}")
