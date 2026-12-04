# Proje Planı

## Teslim ve sunum

- Sunum tarihi: 8 Aralık 2026
- Grup büyüklüğü: 2 kişi
- Sunum hedefi: yaklaşık 16 dakika ve canlı uygulama demosu

## Kapsam

### Zorunlu çekirdek

- State Farm veri setinin incelenmesi
- Sürücü kimliğine göre veri ayrımı
- Basit CNN ve MobileNetV3 deneyleri
- Accuracy, macro F1, sınıf bazında recall ve confusion matrix
- Görüntü/video üzerinde çalışan demo
- Teknik rapor, PowerPoint ve GitHub deposu

### Zaman kalırsa

- Vision Transformer karşılaştırması
- Canlı kamera
- Zamansal tahmin yumuşatma
- El/yüz/poz landmark görselleştirmesi

## Takvim

| Tarih | Teknik çalışma | Eş zamanlı belge çıktısı |
|---|---|---|
| 25–26 Kasım | Proje yapısı, veri indirme ve EDA | Amaç, veri seti ve problem slaytları |
| 27–28 Kasım | Ön işleme, artırma ve küçük CNN | Yöntem bölümü ve CNN anlatımı |
| 29 Kasım–1 Aralık | MobileNetV3 eğitimi | Transfer learning ve deney sonuçları |
| 2 Aralık | ViT deneyi | CNN–ViT karşılaştırma tablosu |
| 3 Aralık | Metrikler ve hata analizi | Sonuçlar ve sınırlılıklar |
| 4–5 Aralık | Demo uygulaması | Kullanım kılavuzu ve demo akışı |
| 6 Aralık | Son düzenlemeler | PDF rapor ve PPTX kontrolü |
| 7 Aralık | Prova | Soru-cevap çalışması |
| 8 Aralık | Sunum | Teslim |

## Risk yönetimi

- Colab GPU bulunamazsa MobileNetV3 ve daha küçük görüntü/batch boyutu kullanılacak.
- ViT yetişmezse proje CNN + MobileNetV3 karşılaştırmasıyla tamamlanacak.
- Canlı kamera sorun çıkarırsa önceden hazırlanmış kısa video ile demo yapılacak.
- Her aşamanın çalışan bir yedeği GitHub'da tutulacak.

