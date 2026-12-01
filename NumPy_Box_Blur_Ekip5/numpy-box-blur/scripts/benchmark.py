"""Aynı çıktı doğrulanarak medyan süreleri karşılaştırır."""
from pathlib import Path
import sys
import time
import statistics
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.box_blur import box_blur, box_blur_reference, box_blur_fast

if __name__ == '__main__':
    img = np.random.default_rng(42).integers(0, 256, (128, 128, 3), dtype=np.uint8)
    print('128 x 128 x 3 uint8, 5 tekrar, medyan milisaniye')
    for k in (3, 7, 15):
        ref = box_blur_reference(img, k)
        for fn in (box_blur_reference, box_blur, box_blur_fast):
            assert np.array_equal(ref, fn(img, k))
            durations = []
            for _ in range(5):
                t = time.perf_counter()
                fn(img, k)
                durations.append((time.perf_counter()-t)*1000)
            print(f'{k:2d} {fn.__name__:20s} {statistics.median(durations):9.3f} ms')
