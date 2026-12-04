# Deneysel Sonuçlar

## Değerlendirme protokolü

Veri seti görüntü bazında rastgele değil, sürücü kimliğine göre bölünmüştür. Eğitim,
doğrulama ve test kümelerinde ortak sürücü bulunmaz. Böylece test sonuçları, modellerin
eğitim sırasında görmediği sürücülere genellemesini ölçer.

## On sınıflı sınıflandırma

| Model | Accuracy | Macro F1 | Parametre | Boyut | Tek görüntü süresi |
|---|---:|---:|---:|---:|---:|
| Basit CNN | %53,22 | %52,16 | 391.946 | 1,51 MB | 2,159 ms |
| MobileNetV3-Small | %58,92 | %57,97 | 1.528.106 | 5,96 MB | 6,202 ms |
| ViT-B/16 | **%68,48** | **%68,01** | 85.806.346 | 327,38 MB | 13,692 ms |

ViT-B/16 en başarılı modeldir. MobileNetV3-Small, boyut ve hız açısından daha uygun
bir dağıtım adayıdır. Basit CNN öğretici bir başlangıç modeli olmakla birlikte yeni
sürücülerde daha düşük başarı göstermiştir.

## İkili güvenli/dikkati dağılmış analizi

200 görüntülük dengeli test alt kümesinde sonuçlar:

| Model | Accuracy | Balanced accuracy | Dikkat dağınıklığı recall | Güvenli sürüş recall |
|---|---:|---:|---:|---:|
| Basit CNN | %85,50 | %65,28 | %90,56 | %40,00 |
| MobileNetV3-Small | %89,00 | %60,56 | %96,11 | %25,00 |
| ViT-B/16 | **%92,00** | %64,44 | **%98,89** | %30,00 |

Yüksek dikkat dağınıklığı recall değeri riskli davranışların çoğunun yakalandığını
gösterir. Ancak düşük güvenli sürüş recall değeri yanlış alarm üretme eğilimini gösterir.
Bu nedenle sonuç yalnızca accuracy ile yorumlanmamalıdır.

## Açıklanabilirlik

Grad-CAM benzeri önem haritaları, ViT-B/16 modelinin bazı doğru telefon örneklerinde
el ve telefon çevresine odaklandığını; bazı yanlış alarm örneklerinde ise yüz, cam ve
arka plan bölgelerine dağıldığını göstermiştir. Bu gözlem, modelin bağlamsal ipuçlarını
da kullanabildiğini ve alan kaymasına duyarlı olduğunu destekler.

## Bilimsel sınırlılık

Sonuçlar tek bir sürücü tabanlı bölmeye aittir. Daha güvenilir bir genelleme tahmini için
gelecek çalışmada GroupKFold ile birden fazla sürücü bölmesi değerlendirilmelidir.
