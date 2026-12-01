# Box Blur — Matematiksel formülasyon

Bu doküman yalnızca eşit ağırlıklı Box Blur filtresini ele alır. Tüm indisler sıfır tabanlıdır. $x$ satır, $y$ sütun ve $c$ renk kanalıdır.

## 1. Piksel ve görüntü matrisi

Gri görüntü $A\in\{0,\ldots,255\}^{H\times W}$; RGB görüntü $I\in\{0,\ldots,255\}^{H\times W\times3}$ biçimindedir. Bir RGB pikseli $I_{x,y}=[R_{x,y},G_{x,y},B_{x,y}]$ olarak temsil edilir. 

Örnek gri matris:

$$
A=\begin{bmatrix}10&20&30\\40&90&60\\70&80&50\end{bmatrix}.
$$

## 2. Kernel ve Hadamard çarpımı

Pozitif tek $k=2p+1$ için $K_{i,j}=1/k^2$ ve $i,j\in\{-p,\ldots,p\}$. Örneğin

$$K=\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}.$$

Pencere ile kernel'in aynı konumdaki elemanları çarpılır ve sonuçlar toplanır. Bu klasik matris çarpımı değildir. Merkezdeki 90 için $(10+20+30+40+90+60+70+80+50)/9=50$ elde edilir.

## 3. Ayrık evrişim

Bir boyutta $(f*g)[n]=\sum_m f[n-m]g[m]$. İki boyutta, bir konum için:

$$ (A*K)_{x,y}=\sum_{i=-p}^{p}\sum_{j=-p}^{p}A_{x-i,y-j}K_{i,j}. $$

İndisler görüntü içinde kaldığı sürece bu denklem doğrudan kullanılabilir. Yukarıdaki 3×3 örnekte $x=y=1$ seçersek:

$$ B_{1,1}=\frac19\sum_{i=-1}^{1}\sum_{j=-1}^{1}A_{1-i,1-j}. $$

| i | j = −1 | j = 0 | j = 1 |
|---|---|---|---|
| −1 | A[2,2]=50 | A[2,1]=80 | A[2,0]=70 |
| 0 | A[1,2]=60 | A[1,1]=90 | A[1,0]=40 |
| 1 | A[0,2]=30 | A[0,1]=20 | A[0,0]=10 |

Sonuç $450/9=50$. Box Blur simetrik olduğundan kernel'in ters çevrilmesi sonucu değiştirmez; bu nedenle slicing kodunda ters çevirme gerekmemektedir.

## 4. Edge padding

Sınır piksellerinde pencerenin bir kısmı görüntü dışına taşar. Her kenara $p=(k-1)/2$ piksel eklenir; en yakın kenar değeri kopyalanır. $P$ padding uygulanmış görüntüdür ve $P_{x+p,y+p}=A_{x,y}$.

$$P_{u,v}=A_{\min(\max(u-p,0),H-1),\min(\max(v-p,0),W-1)}.$$

Örneğin $k=3$, $p=1$:

$$P=\begin{bmatrix}10&10&20&30&30\\10&10&20&30&30\\40&40&90&60&60\\70&70&80&50&50\\70&70&80&50&50\end{bmatrix}.$$

Genel formül:

$$ B_{x,y}=\sum_{i=-p}^{p}\sum_{j=-p}^{p}P_{x+p-i,y+p-j}K_{i,j}. $$

Box Blur için:

$$ B_{x,y}=\frac1{k^2}\sum_{i=-p}^{p}\sum_{j=-p}^{p}P_{x+p-i,y+p-j}. $$

Sol üst piksel için $B_{0,0}=(10+10+20+10+10+20+40+40+90)/9=250/9$. Bir sağındaki piksel için $B_{0,1}=310/9$. Dokuz konumun tamamı:

$$ B=\frac19\begin{bmatrix}250&310&370\\430&450&470\\610&590&570\end{bmatrix}. $$

Kodda kesirli kısım atılarak `uint8` çıktısı oluşturulur:

$$ B_{uint8}=\begin{bmatrix}27&34&41\\47&50&52\\67&65&63\end{bmatrix}. $$

## 5. Daha büyük matris ve indis koşulları

$$ A=\begin{bmatrix}10&20&30&40&50\\20&30&40&50&60\\30&40&250&60&70\\40&50&60&70&80\\50&60&70&80&90\end{bmatrix}. $$

3×3 kernel ile $p=1$, $P$ boyutu 7×7'dir. 250'nin orijinal konumu $(2,2)$, padding sonrası $(3,3)$ olur. İki örnek:

$$ B_{0,0}=\frac19\sum_{i=-1}^1\sum_{j=-1}^1P_{1-i,1-j}=\frac{150}{9}\approx16.67. $$

$$ B_{2,2}=\frac19\sum_{i=-1}^1\sum_{j=-1}^1P_{3-i,3-j}=\frac{650}{9}\approx72.22. $$

Bütün görüntü için dış indis koşulu:

$$\forall(x,y)\in\{0,\ldots,H-1\}\times\{0,\ldots,W-1\}.$$

İç toplamlar her konum için $k^2$ komşuluk değerini ziyaret eder. Birer piksel kaydırma (stride 1) ile çıktı boyutu $H'=H+2p-k+1=H$ ve $W'=W+2p-k+1=W$ olur.

## 6. RGB görüntü ve gerçek kedi matrisi

Üç kanal bağımsız filtrelenir. Renk eksenine padding yapılmaz:

$$ P_{u,v,c}=I_{\min(\max(u-p,0),H-1),\min(\max(v-p,0),W-1),c}. $$

$$ J_{x,y,c}=\frac1{k^2}\sum_{i=-p}^{p}\sum_{j=-p}^{p}P_{x+p-i,y+p-j,c}. $$

$$\forall(x,y,c)\in\{0,\ldots,H-1\}\times\{0,\ldots,W-1\}\times\{0,1,2\}.$$

Orijinal `cat_original.jpg` çözünürlüğü 1084×1536, NumPy boyutu $(1536,1084,3)$; 1.665.024 piksel, 4.995.072 kanal değeri. 3×3 kernel için padding sonrası $(1538,1086,3)$ olur. Seçilen orijinal piksel $I_{768,542}=[140,60,50]$.

Komşuluk matrisleri:

$$ R=\begin{bmatrix}197&175&157\\162&140&127\\120&98&90\end{bmatrix},\quad G=\begin{bmatrix}92&81&75\\70&60&57\\45&34&36\end{bmatrix},\quad B=\begin{bmatrix}63&54&50\\60&50&56\\47&39&50\end{bmatrix}. $$

Her kanalda dokuz değer toplanır:

$$ J_{768,542}=\left[\frac{1266}{9},\frac{550}{9},\frac{469}{9}\right]\approx[140.67,61.11,52.11]. $$

Kaydedilen piksel `[140,61,52]` olur.

## 7. Üç algoritma: aynı matematik

1. Referans: her $(x,y)$ için 3D/2D pencerenin toplamı. Zaman $O(HWCk^2)$.
2. Slicing: $M_{i,j}=P[i:i+H,j:j+W,\ldots]$ olmak üzere $J=\frac1{k^2}\sum_{i=0}^{k-1}\sum_{j=0}^{k-1}M_{i,j}$. Zaman $O(HWCk^2)$, fakat Python'da piksel döngüsü yoktur.
3. Ayrılabilir pencere toplamı: önce yatay, sonra dikey toplam; ara aşamada bölme yapılmaz. Önek toplam $S(t)=\sum_{q=0}^{t-1}a_q$ ise pencere toplamı $S(t+k)-S(t)$. İş yükü padding boyutları dahil $O((H+2p)(W+2p)C)$, son bölme yalnızca bir kez yapılır. Büyük kernel için avantajlıdır.

Her üç yöntem `int64` ile toplar ve son adımda tam sayı bölüm kullanır. Aynı girdi, aynı padding ve aynı kernel ile aynı çıktı elde edilir.

## 8. Kernel boyutu deneyi

| k | p | Örnek sayısı (merkez dahil) | Katsayı |
|---:|---:|---:|---:|
| 3 | 1 | 9 | 1/9 |
| 7 | 3 | 49 | 1/49 |
| 15 | 7 | 225 | 1/225 |
| 31 | 15 | 961 | 1/961 |
| 61 | 30 | 3721 | 1/3721 |

Pencere genişledikçe daha geniş komşuluk ortalamaya katılır. İnce detaylar ve keskin geçişler genellikle daha fazla yumuşar. Bütün sonuçlar aynı orijinal dosyadan üretilmiştir; ardışık olarak birbirine filtre uygulanmamıştır.

![Kernel boyutu karşılaştırması](../results/comparison.jpg)

![Aynı bölgeden yakın plan](../results/comparison_zoom.jpg)
