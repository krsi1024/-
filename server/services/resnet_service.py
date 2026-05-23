import os
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

CLASS_NAMES = [
    'daishan_island',
    'dinghai_oldtown',
    'dongji_island',
    'huaniao_island',
    'putuoshan',
    'shengsi_islands',
    'shenjiamen_port',
    'taohua_island',
    'xiushan_island',
    'zhujiajian',
]

CLASS_TO_SPOT = {
    'daishan_island': '岱山岛',
    'dinghai_oldtown': '定海古城',
    'dongji_island': '东极岛',
    'huaniao_island': '花鸟岛',
    'putuoshan': '普陀山',
    'shengsi_islands': '嵊泗列岛',
    'shenjiamen_port': '沈家门渔港',
    'taohua_island': '桃花岛',
    'xiushan_island': '秀山岛',
    'zhujiajian': '朱家尖',
}

_model = None
_device = None

_transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])


def _load_model():
    global _model, _device
    if _model is not None:
        return _model, _device

    _device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    _model = models.resnet50(weights=None)
    _model.fc = nn.Sequential(
        nn.Dropout(0.4),
        nn.Linear(2048, 512),
        nn.ReLU(inplace=True),
        nn.Dropout(0.2),
        nn.Linear(512, len(CLASS_NAMES))
    )

    model_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        '..', '..', 'pth', 'zhoushan', 'best_model.pth'
    )
    state_dict = torch.load(model_path, map_location=_device, weights_only=True)
    _model.load_state_dict(state_dict)
    _model.to(_device)
    _model.eval()

    return _model, _device


def recognize_spot(image_path, spot_names):
    model, device = _load_model()

    image = Image.open(image_path).convert('RGB')
    input_tensor = _transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(input_tensor)
        probs = torch.softmax(output, dim=1)
        confidence, predicted = torch.max(probs, 1)

    class_name = CLASS_NAMES[predicted.item()]
    conf = round(confidence.item(), 4)
    spot_name_cn = CLASS_TO_SPOT.get(class_name)

    matched_name = None
    if spot_name_cn and spot_name_cn in spot_names:
        matched_name = spot_name_cn
    elif spot_name_cn:
        for name in spot_names:
            if spot_name_cn in name or name in spot_name_cn:
                matched_name = name
                break

    return {"spot_name": matched_name, "confidence": conf}
