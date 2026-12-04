# Veri Klasörü

Veri seti boyutu ve kullanım koşulları nedeniyle GitHub'a yüklenmez.

Beklenen yerleşim:

```text
data/
├── raw/
│   ├── driver_imgs_list.csv
│   └── imgs/
│       └── train/
│           ├── c0/
│           ├── c1/
│           └── ... c9/
└── processed/
```

Kaggle API anahtarı olan `kaggle.json` hiçbir zaman bu klasöre veya GitHub'a
eklenmemelidir. Google Colab'da anahtar, Secrets bölümü üzerinden kullanılacaktır.

# Veri seti

Bu projede Kaggle üzerindeki State Farm Distracted Driver Detection veri seti kullanılır.
Veri seti GitHub'a eklenmez.

Beklenen yerleşim:

```text
data/
└── raw/
    ├── driver_imgs_list.csv
    └── imgs/
        └── train/
            ├── c0/
            ├── c1/
            └── ... c9/
```

Sürücü tabanlı ayrım özeti:

- Eğitim: 15.538 görüntü, 18 sürücü
- Doğrulama: 3.361 görüntü, 4 sürücü
- Test: 3.525 görüntü, 4 sürücü

Bu üç kümede ortak sürücü bulunmaz.
