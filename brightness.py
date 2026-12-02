import numpy as np

def adjust_brightness(img: np.ndarray, value: int) -> np.ndarray:
    """
    Saf NumPy ile görüntünün parlaklığını değiştirir.
    value > 0 ise aydınlatır, value < 0 ise karartır.
    """
    # uint8 taşmasını (overflow) önlemek için işaretli int16 tipine çevir
    img_int = img.astype(np.int16)

    # NumPy broadcasting ile tüm piksel kanallarına değeri ekle
    brightened = img_int + value

    # 0'dan küçükleri 0'a, 255'ten büyükleri 255'e sabitle
    clipped = np.clip(brightened, 0, 255)

    # Kaydedilebilir görüntü formatı için tekrar uint8'e döndür
    return clipped.astype(np.uint8)

