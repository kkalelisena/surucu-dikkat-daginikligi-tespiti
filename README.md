# Sürücü Dikkat Dağınıklığı Tespiti

Araç içi kamera görüntülerinden sürücü davranışını sınıflandıran ve dikkat dağıtıcı
davranışları analiz eden görüntü işleme projesi. Çalışma; sıfırdan eğitilen Basit CNN,
MobileNetV3-Small ve ViT-B/16 modellerini aynı sürücü tabanlı test düzeninde karşılaştırır.

## Neden sürücü tabanlı bölme?

State Farm veri setindeki aynı sürücünün görüntüleri rastgele şekilde hem eğitim hem
test kümesine girerse model davranıştan çok kişiyi, kıyafeti veya araç içini ezberleyebilir.
Bu nedenle 26 sürücü birbirinden tamamen ayrılmıştır:

| Bölüm | Görüntü | Sürücü |
|---|---:|---:|
| Eğitim | 15.538 | 18 |
| Doğrulama | 3.361 | 4 |
| Test | 3.525 | 4 |

Eğitim, doğrulama ve test kümelerinde ortak sürücü yoktur. Böylece sonuçlar, modelin
daha önce görmediği kişilere genelleme becerisini ölçer.

## Veri seti ve sınıflar

Ana veri seti: [State Farm Distracted Driver Detection](https://www.kaggle.com/competitions/state-farm-distracted-driver-detection/data)

- 22.424 adet, 640×480 piksel, RGB görüntü
- 26 farklı sürücü
- 10 davranış sınıfı
- Bozuk görüntü sayısı: 0

| Kod | Davranış | Kod | Davranış |
|---|---|---|---|
| c0 | Güvenli sürüş | c5 | Radyo kullanma |
| c1 | Sağ elle mesajlaşma | c6 | İçecek tüketme |
| c2 | Sağ elle telefonla konuşma | c7 | Arkaya uzanma |
| c3 | Sol elle mesajlaşma | c8 | Saç / makyaj |
| c4 | Sol elle telefonla konuşma | c9 | Yolcuyla konuşma |

Veri seti lisans ve boyut nedeniyle bu depoya eklenmemiştir.

## Kullanılan yöntemler

- Görüntüler 224×224 boyutuna getirilmiş ve ImageNet ortalama/standart sapmasıyla normalize edilmiştir.
- Eğitimde parlaklık, kontrast, doygunluk ve küçük açılı döndürme uygulanmıştır.
- Yatay çevirme, sağ/sol etiketlerinin anlamını bozacağı için kullanılmamıştır.
- Basit CNN sıfırdan eğitilmiştir.
- MobileNetV3-Small ve ViT-B/16 için transfer öğrenme ve kontrollü fine-tuning uygulanmıştır.
- Değerlendirmede accuracy, macro F1, confusion matrix, model boyutu ve tek görüntü tahmin süresi kullanılmıştır.

## Sonuçlar

Test kümesi eğitimde görülmeyen dört sürücüden oluşmaktadır.

| Model | Test accuracy | Macro F1 | Model boyutu | Tahmin süresi* |
|---|---:|---:|---:|---:|
| Basit CNN | %53,22 | %52,16 | 1,51 MB | 2,159 ms |
| MobileNetV3-Small | %58,92 | %57,97 | 5,96 MB | 6,202 ms |
| **ViT-B/16** | **%68,48** | **%68,01** | 327,38 MB | 13,692 ms |

\* Colab T4 ortamında, batch size 1 ile ölçülmüştür.

ViT-B/16 en yüksek sınıflandırma başarısını verirken MobileNetV3-Small daha küçük ve
daha hafif bir alternatif sunmuştur. Basit CNN en hızlı modeldir ancak yeni sürücülere
genelleme başarısı sınırlı kalmıştır.

On sınıflı tahminler güvenli/dikkati dağılmış biçiminde ikiliye indirildiğinde ViT-B/16
%92 doğruluk ve %98,89 dikkat dağınıklığı recall değeri vermiştir. Buna karşılık güvenli
sürüş recall değeri %30'dur; sistemin yanlış alarm üretme riski önemli bir sınırlamadır.

## Demo

[![Sunum demosunu Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kkalelisena/surucu-dikkat-daginikligi-tespiti/blob/main/notebooks/04_sunum_demo.ipynb)

Sunum için sadeleştirilmiş `04_sunum_demo.ipynb` dosyası yalnızca gerekli hücreleri
içerir. Colab'da açıldıktan sonra **Çalışma zamanı > Tümünü çalıştır** seçeneğiyle
başlatılabilir; Drive izni verildikten sonra final Gradio arayüzü otomatik açılır.

Gradio tabanlı demo üç bölümden oluşur:

1. **Test ve model karşılaştırması:** Eğitimde görülmeyen test sürücülerinden örnek seçer ve üç modeli karşılaştırır.
2. **Harici araç içi görüntü:** State Farm dışındaki görüntüler için CLIP tabanlı deneysel stres testi uygular; güven yetersizse “Emin değil” der.
3. **Kamera — deneysel:** Tek kareyi analiz eder. Veri alanı farklı olduğu için ana başarı kanıtı olarak kullanılmaz.

Demo, canlı araç güvenlik ürünü değil akademik bir prototiptir. Ana nicel sonuçlar yalnızca
sürücü tabanlı State Farm test kümesine aittir.

## Kurulum

```bash
git clone https://github.com/kkalelisena/surucu-dikkat-daginikligi-tespiti.git
cd surucu-dikkat-daginikligi-tespiti
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Veri setini Kaggle'dan indirip `data/raw/` altına yerleştirin. Model ağırlıkları GitHub
boyut sınırı nedeniyle depoya eklenmemiştir; çalışma defterleri ağırlıkları Google Drive'a
kaydedecek şekilde hazırlanmıştır.

## Depo yapısı

```text
├── app/          # Gradio arayüzü ve demo açıklaması
├── data/         # Veri setini edinme ve yerleşim bilgileri
├── docs/         # Teknik sonuçlar, kullanım kılavuzu ve soru bankası
├── notebooks/    # Colab çalışma defterleri
├── reports/      # Teslim raporu (PDF)
├── slides/       # Teslim sunumu (PPTX)
├── src/          # Model ve sınıf tanımları
└── tests/        # Basit otomatik kontroller
```

## Rapor ve sunum

- [Proje raporu](reports/Surucu_Dikkat_Daginikligi_Raporu.pdf)
- [Sunum dosyası](slides/Surucu_Dikkat_Daginikligi_Sunumu.pptx)
- [Kullanım kılavuzu](docs/KULLANIM_KILAVUZU.md)
- [Deneysel sonuçlar](docs/SONUCLAR.md)

## Sınırlılıklar

- Veri seti kontrollü ve tek kamera düzenine yakındır; harici fotoğraf ve webcam görüntülerinde alan kayması oluşur.
- Test kümesi dört sürücü içerir; sonuçlar farklı sürücü bölmelerinde değişebilir.
- Güvenli sürüş recall değeri düşüktür ve yanlış alarm riski vardır.
- Sistem gerçek araç kullanımına hazır değildir; sürüş sırasında kullanılmamalıdır.

Bu depo eğitim ve akademik değerlendirme amacıyla hazırlanmıştır.

