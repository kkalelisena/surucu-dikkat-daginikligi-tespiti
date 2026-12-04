"""Veri setindeki sınıfların tek ve ortak tanımı.

Bu dosya eğitim, değerlendirme ve demo tarafından ortak kullanılacaktır. Böylece
sınıf adlarının farklı dosyalarda yanlış veya farklı yazılması önlenir.
"""

CLASS_NAMES_TR = {
    "c0": "Güvenli sürüş",
    "c1": "Sağ elle mesajlaşma",
    "c2": "Sağ elle telefonla konuşma",
    "c3": "Sol elle mesajlaşma",
    "c4": "Sol elle telefonla konuşma",
    "c5": "Radyo kullanma",
    "c6": "İçecek tüketme",
    "c7": "Arkaya uzanma",
    "c8": "Saç / makyaj",
    "c9": "Yolcuyla konuşma",
}

# Bu seviyeler veri setinin etiketi değildir. Demo için oluşturulmuş açıklanabilir,
# proje-tanımlı bir risk eşlemesidir ve raporda bu şekilde belirtilmelidir.
RISK_LEVELS = {
    "c0": "Düşük",
    "c9": "Orta",
    "c5": "Orta",
    "c1": "Yüksek",
    "c2": "Yüksek",
    "c3": "Yüksek",
    "c4": "Yüksek",
    "c6": "Yüksek",
    "c7": "Yüksek",
    "c8": "Yüksek",
}


def get_class_name(class_id: str) -> str:
    """Bir sınıf kodunu Türkçe davranış adına dönüştürür."""
    if class_id not in CLASS_NAMES_TR:
        raise ValueError(f"Bilinmeyen sınıf kodu: {class_id}")
    return CLASS_NAMES_TR[class_id]


def get_risk_level(class_id: str) -> str:
    """Bir davranış sınıfı için proje-tanımlı risk seviyesini döndürür."""
    if class_id not in RISK_LEVELS:
        raise ValueError(f"Bilinmeyen sınıf kodu: {class_id}")
    return RISK_LEVELS[class_id]

