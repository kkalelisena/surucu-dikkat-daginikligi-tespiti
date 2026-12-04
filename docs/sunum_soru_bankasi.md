# Sunum Soru Bankası

## Neden bu konuyu seçtiniz?

Sürücü dikkat dağınıklığı, görüntü sınıflandırma tekniklerinin gerçek bir probleme
uygulanabildiği ve modelin hızının da doğruluk kadar önemli olduğu bir problemdir.

## Neden veriyi rastgele bölmediniz?

Aynı sürücüye ait çok benzer görüntüler eğitim ve test kümelerine dağılırsa model
davranıştan çok kişinin görünüşünü öğrenebilir. Sürücü bazlı ayrım, hiç görülmemiş
bir kişide genelleme başarısını daha dürüst ölçer.

## Risk seviyesi veri setinde var mı?

Hayır. Veri seti yalnızca 10 davranış sınıfını verir. Risk seviyesi, demo sonucunu
anlaşılır göstermek için proje kapsamında tanımlanan bir eşlemedir.

## Neden MobileNetV3?

Taşınabilir ve gerçek zamanlı uygulamalar için görece küçük ve hızlıdır. Projede
yalnızca doğruluğu değil, model boyutu ve kare işleme süresini de değerlendireceğiz.

## Bu sistem gerçek bir arabada kullanılabilir mi?

Bu haliyle hayır. Ders prototipidir. Kontrollü veriyle eğitilmiştir; farklı kamera
açıları, gece koşulları, gözlük, kısmi kapanma ve gerçek sürüş koşullarında kapsamlı
doğrulama yapılmadan güvenlik sistemi olarak kullanılamaz.

