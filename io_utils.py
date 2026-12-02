import numpy as np
from PIL import Image

def load_image(path: str) -> np.ndarray:
    """Görüntüyü okur, 3 kanallı RGB formatına çevirir ve NumPy dizisi döndürür."""
    img = Image.open(path).convert("RGB")
    return np.array(img)

def save_image(array: np.ndarray, path: str) -> None:
    """uint8 tipindeki NumPy dizisini görüntü dosyası olarak kaydeder."""
    img = Image.fromarray(array)
    img.save(path)

gorsel_yukle = load_image
gorsel_kaydet = save_image
