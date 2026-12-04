import torch

from src.models import SimpleCNN


def test_simple_cnn_output_shape():
    model = SimpleCNN(num_classes=10).eval()
    with torch.no_grad():
        output = model(torch.zeros(2, 3, 224, 224))
    assert output.shape == (2, 10)
