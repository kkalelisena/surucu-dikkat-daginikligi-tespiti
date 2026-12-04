"""Kayıtlı üç modeli tek görüntü üzerinde karşılaştıran yerel Gradio arayüzü.

Model ağırlıkları depoya eklenmez. Çalıştırmadan önce README'de belirtilen adlarla
`artifacts/models/` klasörüne kopyalanmalıdır.
"""

from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

import gradio as gr
import pandas as pd
import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.class_config import CLASS_NAMES_TR  # noqa: E402
from src.models import SimpleCNN, build_mobilenet_v3_small, build_vit_b16  # noqa: E402
from src.transforms import build_eval_transform  # noqa: E402

MODEL_DIR = ROOT / "artifacts" / "models"
MODEL_FILES = {
    "Basit CNN": MODEL_DIR / "simple_cnn_weights.pt",
    "MobileNetV3-Small": MODEL_DIR / "mobilenet_v3_small_weights.pt",
    "ViT-B/16": MODEL_DIR / "vit_b16_weights.pt",
}


def _extract_state_dict(checkpoint: object) -> dict[str, torch.Tensor]:
    if isinstance(checkpoint, dict):
        for key in ("model_state_dict", "state_dict"):
            if key in checkpoint and isinstance(checkpoint[key], dict):
                return checkpoint[key]
        return checkpoint
    raise TypeError("Model dosyası geçerli bir state_dict içermiyor.")


@lru_cache(maxsize=1)
def load_models() -> dict[str, torch.nn.Module]:
    missing = [str(path) for path in MODEL_FILES.values() if not path.exists()]
    if missing:
        raise FileNotFoundError("Eksik model ağırlıkları:\n" + "\n".join(missing))

    models = {
        "Basit CNN": SimpleCNN(num_classes=10),
        "MobileNetV3-Small": build_mobilenet_v3_small(10, pretrained=False),
        "ViT-B/16": build_vit_b16(10, pretrained=False),
    }
    for name, model in models.items():
        checkpoint = torch.load(MODEL_FILES[name], map_location="cpu", weights_only=True)
        model.load_state_dict(_extract_state_dict(checkpoint))
        model.eval()
    return models


def analyze(image: Image.Image | None) -> pd.DataFrame:
    if image is None:
        return pd.DataFrame(columns=["Model", "Tahmin", "Güven"])
    tensor = build_eval_transform()(image.convert("RGB")).unsqueeze(0)
    rows = []
    with torch.inference_mode():
        for name, model in load_models().items():
            probabilities = torch.softmax(model(tensor), dim=1)[0]
            confidence, class_index = probabilities.max(dim=0)
            class_id = f"c{class_index.item()}"
            rows.append(
                {
                    "Model": name,
                    "Tahmin": CLASS_NAMES_TR[class_id],
                    "Güven": f"%{100 * confidence.item():.2f}",
                }
            )
    return pd.DataFrame(rows)


with gr.Blocks(title="Sürücü Dikkat Dağınıklığı Analizi") as demo:
    gr.Markdown(
        "# Sürücü Dikkat Dağınıklığı Analizi\n"
        "Bir araç içi görüntü yükleyerek üç modelin tahminini karşılaştırın. "
        "Bu ekran akademik prototiptir; gerçek araç güvenlik sistemi değildir."
    )
    image_input = gr.Image(type="pil", label="Araç içi sürücü görüntüsü")
    analyze_button = gr.Button("Üç modelle analiz et", variant="primary")
    output = gr.Dataframe(headers=["Model", "Tahmin", "Güven"], interactive=False)
    analyze_button.click(analyze, inputs=image_input, outputs=output)


if __name__ == "__main__":
    demo.launch()
