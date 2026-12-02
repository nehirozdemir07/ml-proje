from io_utils import load_image, save_image
from brightness import adjust_brightness

if __name__ == "__main__":
    # 1. Görüntüyü matris olarak yükle
    img = load_image("images/test.jpeg")

    print("Boyut (Yükseklik, Genişlik, Kanal):", img.shape)
    print("Veri tipi:", img.dtype)
    print("Min / Max piksel değeri:", img.min(), "/", img.max())
    print("-" * 40)

    # 2. Hatalı yöntem: doğrudan uint8 toplama (sunumda taşma kanıtı için)
    hatali_parlak = img + 50
    save_image(hatali_parlak, "images/parlak_hatali.jpg")

    # 3. Doğru yöntem: int16 + np.clip ile aydınlatma ve karartma
    dogru_parlak = adjust_brightness(img, 50)
    dogru_karanlik = adjust_brightness(img, -50)

    save_image(dogru_parlak, "images/parlak_dogru.jpeg")
    save_image(dogru_karanlik, "images/karanlik_dogru.jpeg")

    # 4. Sol üst köşe pikseli üzerinden sayısal karşılaştırma
    print("Orijinal sol üst piksel:", img[0, 0])
    print("Hatalı (+50) piksel:    ", hatali_parlak[0, 0])
    print("Doğru (+50) piksel:     ", dogru_parlak[0, 0])
    print("Doğru (-50) piksel:     ", dogru_karanlik[0, 0])

    