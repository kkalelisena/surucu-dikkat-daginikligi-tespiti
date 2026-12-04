from src.evaluation import binary_metrics, multiclass_metrics, to_binary_labels


def test_binary_label_conversion():
    assert to_binary_labels([0, 1, 5, 9]).tolist() == [0, 1, 1, 1]


def test_perfect_metrics():
    assert multiclass_metrics([0, 1, 2], [0, 1, 2])["accuracy"] == 1.0
    assert binary_metrics([0, 1, 2], [0, 1, 2])["accuracy"] == 1.0
