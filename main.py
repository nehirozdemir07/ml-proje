import numpy as np
from io_utils import gorsel_yukle, gorsel_kaydet

def negatif_yap(img: np.ndarray) -> np.ndarray:
    """Her piksel değerini 255'ten çıkararak negatif filtre uygular."""
    return 255 - img

# Test ve Örnek Kullanım Kısmı
if __name__ == "__main__":
    # Klasöründeki dosya isimlerine göre güncellendi
    test_dosyalari = [
        ("kedi.png", "negatif_kedi.jpg"),           # Standart renkli görsel (RGB)
        ("seffaf.png", "negatif_seffaf.jpg"),       # Şeffaf PNG testi (RGBA -> RGB)
        ("siyah_beyaz.png", "negatif_sb.jpg")       # Siyah-beyaz görsel testi (Gri -> RGB)
    ]

    for giris_dosyasi, cikis_dosyasi in test_dosyalari:
        try:
            img = gorsel_yukle(giris_dosyasi)
            negatif_img = negatif_yap(img)

            print(f"--- {giris_dosyasi} Testi ---")
            print("Goruntu Boyutu (H, W, C):", img.shape)
            print("Orijinal Sol Ust Piksel [R, G, B]:", img[0, 0])
            print("Negatif Sol Ust Piksel [R, G, B]:", negatif_img[0, 0])

            gorsel_kaydet(negatif_img, cikis_dosyasi)
            print(f"Basarili! '{cikis_dosyasi}' olusturuldu.\n")
            
        except FileNotFoundError:
            print(f"Bilgi: '{giris_dosyasi}' klasorde bulunamadi, atlandi.\n")
