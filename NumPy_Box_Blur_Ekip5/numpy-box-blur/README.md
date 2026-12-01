# NumPy Box Blur | Pikselden Evrişime

**Ekip 5 — Saf NumPy ile görüntü bulanıklaştırma**

Bu eğitim projesi gri tonlamalı ve RGB görüntülere eşit ağırlıklı kutu filtresi (Box Blur) uygular. Matematiksel evrişimden edge padding'e, piksel döngülerinden NumPy slicing ve hızlandırılmış pencere toplamına uzanan tek bir filtre çalışmasıdır.

![Box Blur karşılaştırması](results/comparison.jpg)

## Matematik

Tek boyutlu kernel genişliği $k$ pozitif tek tam sayı, padding miktarı $p=(k-1)/2$ ve her kernel katsayısı $1/k^2$'dir.

$$J_{x,y,c}=\frac{1}{k^2}\sum_{i=-p}^{p}\sum_{j=-p}^{p}P_{x+p-i,y+p-j,c}$$

R, G ve B kanalları birbirinden bağımsız işlenir. `edge` padding kullanılır; giriş ve çıkış boyutları aynıdır.

Ayrıntılı [matematiksel formülasyon ve örnekler](docs/MATHEMATICS.md), [PDF sunumu](docs/Pikselden_Evrisime_Box_Blur.pdf) ve [PowerPoint sunumu](docs/Pikselden_Evrisime_Box_Blur.pptx).

## Kurulum ve çalıştırma

Python 3 ve NumPy/Pillow gerekir. Filtre hesaplamaları yalnızca NumPy ile yapılır; Pillow dosya okuma, kaydetme ve görsel sunum için kullanılır.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/generate.py
python scripts/benchmark.py
```

Kendi görüntünüzü işlemek için:

```bash
python scripts/generate.py --input images/cat_original.jpg --output results
```

Python kullanımı:

```python
from PIL import Image
import numpy as np
from src.box_blur import box_blur, box_blur_fast

img = np.array(Image.open('images/cat_original.jpg').convert('RGB'))
out = box_blur(img, 3)       # k² dilimle toplama
out_large = box_blur_fast(img, 61)  # aynı filtre, hızlı pencere toplamı
Image.fromarray(out).save('blurred.png')
```

## Deney sonuçları

| Kernel | Padding | Sonuç |
|---|---:|---|
| 3×3 | 1 | [PNG](results/box_blur_03.png) |
| 7×7 | 3 | [PNG](results/box_blur_07.png) |
| 15×15 | 7 | [PNG](results/box_blur_15.png) |
| 31×31 | 15 | [PNG](results/box_blur_31.png) |
| 61×61 | 30 | [PNG](results/box_blur_61.png) |

Girdi: 1536×1084×3 RGB, `uint8`. Bütün PNG çıktıları orijinal çözünürlüktedir. Karşılaştırma görselleri sunum için küçültülmüş veya aynı merkez bölgesinden kırpılmıştır.

![Yakın plan](results/comparison_zoom.jpg)

## Proje yapısı

```text
src/                  # Üç eşdeğer Box Blur algoritması
tests/                # Matematiksel doğrulama ve sınır durumları
scripts/              # Görsel üretimi ve performans ölçümü
images/               # Orijinal kedi görseli
results/              # Tam çözünürlüklü çıktılar, karşılaştırmalar, raporlar
docs/                 # Matematiksel açıklama ve sunum
requirements.txt
```

## Doğrulama ve performans

Yedi test; elle çözülen matris, k=1, sabit görüntü, dar görüntüler, bağımsız RGB kanalları, yöntemlerin eşitliği ve geçersiz girdileri kontrol eder. [Test raporu](results/test_report.txt) ve [ölçülen süreler](results/benchmark.txt) arşivde bulunur. Süreler çalıştırılan donanıma ve NumPy sürümüne göre değişir.

## Kapsam ve görsel hakları

Yalnızca Box Blur. Kullanıcının sağladığı kedi görselinin üçüncü taraf yayın/dağıtım hakları doğrulanmamıştır; herkese açık bir depoya yüklemeden önce izin durumunu kontrol edin. Kod veya görseller için otomatik bir lisans seçilmemiştir.
