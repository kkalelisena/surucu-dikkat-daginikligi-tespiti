# Demo Uygulaması

Planlanan arayüz Streamlit ile geliştirilecektir.

İlk sürüm görüntü yükleme, ikinci sürüm video, zaman kalırsa üçüncü sürüm canlı
kamera desteği sunacaktır. Demo, tahmin sınıfını, güven yüzdesini ve proje-tanımlı
risk seviyesini gösterecektir.

# Demo uygulaması

Final demo Google Colab'da Gradio ile çalıştırılmıştır. Arayüz üç sekmeden oluşur:

1. Sürücü tabanlı test kümesinden örnek ve üç model karşılaştırması
2. Harici araç içi görüntüler için deneysel CLIP analizi
3. Deneysel kamera fotoğrafı analizi

Notebook, model ağırlıklarını Google Drive'daki `DikkatAI/models/` klasöründen okur.
Model ağırlıkları boyutları ve lisans koşulları nedeniyle GitHub'a eklenmemiştir.

Ana bilimsel demo birinci sekmedir. Harici görüntü ve kamera sekmeleri alan kaymasını
göstermek için deneysel olarak sunulmalıdır.

Yerel, sade üç-model karşılaştırma arayüzü için ağırlıkları şu adlarla yerleştirin:

```text
artifacts/models/simple_cnn_weights.pt
artifacts/models/mobilenet_v3_small_weights.pt
artifacts/models/vit_b16_weights.pt
```

Ardından depo kökünde:

```bash
python app/gradio_demo.py
```
