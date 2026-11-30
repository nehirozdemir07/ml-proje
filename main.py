import numpy as np
from io_utils import gorsel_yukle, gorsel_kaydet

def negatif_yap(img: np.ndarray) -> np.ndarray:
     """Her piksel değerini 255'ten çıkararak negatif filtre uygular."""
     return 255 - img

# Örnek kullanım
if __name__ == "__main__":
    img = gorsel_yukle("kedi.png")
    negatif_img = negatif_yap(img)

    print("Goruntu Boyutu:", img.shape)
    print("Orijinal Sol Ust Piksel [R, G, B]:", img[0, 0])
    print("Negatif Sol Ust Piksel [R, G, B]:", negatif_img[0,0])

    gorsel_kaydet(negatif_img, "negatif_gorsel.jpg")
    print("Tamamlandı! 'negatif_gorsel.jpg' dosyası oluşturuldu.")