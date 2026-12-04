# Kullanım Kılavuzu

## 1. Gereksinimler

- Python 3.10 veya daha yeni sürüm
- Eğitim için CUDA destekli GPU önerilir
- Kaggle hesabı ve yarışma kurallarının kabul edilmiş olması
- Google Drive (Colab çıktılarının kalıcı saklanması için)

## 2. Veri setini hazırlama

1. Kaggle'daki State Farm Distracted Driver Detection sayfasına girin.
2. Yarışma kurallarını kabul edip veri setini indirin.
3. `driver_imgs_list.csv` ile `imgs/train/` klasörünü `data/raw/` altına yerleştirin.
4. Ham veriyi GitHub'a yüklemeyin.

## 3. Ortamı kurma

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

Google Colab kullanıldığında çalışma zamanı türü GPU olarak seçilmelidir. GPU kotası
dolmuşsa değerlendirme ve demo CPU'da çalışabilir fakat ViT daha yavaş olur.

## 4. Çalışma sırası

1. Veri analizi notebookunu çalıştırın; görüntü bütünlüğünü ve sürücü tabanlı bölmeyi doğrulayın.
2. Basit CNN, MobileNetV3-Small ve ViT-B/16 modellerini sırasıyla eğitin.
3. En iyi doğrulama kaybına sahip ağırlıkları kaydedin.
4. Test değerlendirmesini yalnızca eğitim tamamlandıktan sonra bir kez çalıştırın.
5. Final demo notebookunu açıp Drive'ı bağlayın ve gerekli hücreleri yukarıdan aşağıya çalıştırın.

## 5. Demo kullanımı

### Test ve model karşılaştırması

“Rastgele Test Görüntüsü” veya sınıf seçerek “Temsilî Örnek Göster” düğmesine basın.
Arayüz gerçek etiketi, üç modelin tahminini ve güven değerlerini gösterir.

### Harici görüntü

Araç içini ve sürücünün üst gövdesini birlikte gösteren bir fotoğraf yükleyin. Harici
görüntü analizi CLIP ile yapılan deneysel bir stres testidir. Güven ve birinci/ikinci
sınıf farkı yetersizse sistem “Emin değil” sonucunu üretir.

### Kamera

Kamera sekmesinde tek kare çekip analiz düğmesine basın. Webcam açısı eğitim alanından
farklı olduğu için bu sonuç nicel başarı kanıtı değildir.

## 6. Sonuçların yorumlanması

- Test kümesi bölümünde gerçek sınıf, model tahmini ve güven değeri birlikte incelenir.
- Üç modelin aynı görüntü üzerindeki çıktıları karşılaştırılabilir.
- “Emin değil” sonucu, harici görüntü için yeterli karar kanıtı bulunmadığını belirtir.
- Harici görüntü ve kamera sonuçları deneysel olup test kümesi başarısıyla aynı anlamda yorumlanmamalıdır.

## 7. Sık karşılaşılan sorunlar

- `NameError`: Çalışma zamanı sıfırlanmıştır; hücreleri yukarıdan aşağıya tekrar çalıştırın.
- Model dosyası bulunamadı: Drive yolu ve dosya adını kontrol edin.
- GPU yok: Demo CPU'da açılabilir; eğitim süresi belirgin biçimde uzar.
- Harici görüntü yanlış sınıflanıyor: Bu, State Farm ile harici görüntü arasındaki alan kaymasıdır; sonucu kesin gerçek olarak sunmayın.
