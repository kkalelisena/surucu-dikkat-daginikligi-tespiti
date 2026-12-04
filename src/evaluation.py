"""Model tahminlerini değerlendirmek için küçük yardımcılar."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score


def multiclass_metrics(y_true: Iterable[int], y_pred: Iterable[int]) -> dict[str, float]:
    """On sınıflı accuracy ve macro F1 değerlerini hesaplar."""
    true = np.asarray(list(y_true))
    pred = np.asarray(list(y_pred))
    return {
        "accuracy": float(accuracy_score(true, pred)),
        "macro_f1": float(f1_score(true, pred, average="macro")),
    }


def to_binary_labels(class_ids: Iterable[int]) -> np.ndarray:
    """c0'ı güvenli (0), c1-c9'u dikkati dağılmış (1) biçimine dönüştürür."""
    values = np.asarray(list(class_ids), dtype=int)
    return (values != 0).astype(int)


def binary_metrics(y_true: Iterable[int], y_pred: Iterable[int]) -> dict[str, float]:
    """Güvenli/dikkati dağılmış değerlendirmesini hesaplar."""
    true = to_binary_labels(y_true)
    pred = to_binary_labels(y_pred)
    return {
        "accuracy": float(accuracy_score(true, pred)),
        "balanced_accuracy": float(balanced_accuracy_score(true, pred)),
        "macro_f1": float(f1_score(true, pred, average="macro")),
    }
