"""Projede kullanılan model mimarileri.

Önceden eğitilmiş ağırlıkların indirilmesi ve eğitim döngüleri Colab notebooklarında
yürütülür. Bu modül mimarileri tek yerde toplar.
"""

from __future__ import annotations

import torch
from torch import nn
from torchvision import models


class SimpleCNN(nn.Module):
    """Dört evrişim bloğu ve global average pooling kullanan başlangıç modeli."""

    def __init__(self, num_classes: int = 10) -> None:
        super().__init__()
        channels = (3, 32, 64, 128, 256)
        blocks: list[nn.Module] = []
        for in_channels, out_channels in zip(channels[:-1], channels[1:]):
            blocks.extend(
                [
                    nn.Conv2d(in_channels, out_channels, kernel_size=3, padding=1),
                    nn.BatchNorm2d(out_channels),
                    nn.ReLU(inplace=True),
                    nn.MaxPool2d(kernel_size=2),
                ]
            )
        self.features = nn.Sequential(*blocks)
        self.global_pool = nn.AdaptiveAvgPool2d((1, 1))
        self.classifier = nn.Sequential(
            nn.Flatten(), nn.Dropout(p=0.30), nn.Linear(256, num_classes)
        )

    def forward(self, images: torch.Tensor) -> torch.Tensor:
        return self.classifier(self.global_pool(self.features(images)))


def build_mobilenet_v3_small(num_classes: int = 10, pretrained: bool = True) -> nn.Module:
    """Son katmanı proje sınıflarına uyarlanmış MobileNetV3-Small döndürür."""
    weights = models.MobileNet_V3_Small_Weights.DEFAULT if pretrained else None
    model = models.mobilenet_v3_small(weights=weights)
    in_features = model.classifier[-1].in_features
    model.classifier[-1] = nn.Linear(in_features, num_classes)
    return model


def build_vit_b16(num_classes: int = 10, pretrained: bool = True) -> nn.Module:
    """Sınıflandırma başlığı değiştirilmiş ViT-B/16 döndürür."""
    weights = models.ViT_B_16_Weights.DEFAULT if pretrained else None
    model = models.vit_b_16(weights=weights)
    in_features = model.heads.head.in_features
    model.heads.head = nn.Linear(in_features, num_classes)
    return model
