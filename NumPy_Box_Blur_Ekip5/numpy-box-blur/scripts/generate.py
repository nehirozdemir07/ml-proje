"""Orijinal fotoğraftan bütün Box Blur deneylerini yeniden üret."""
from pathlib import Path
import sys
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.box_blur import box_blur_fast


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT/'images/cat_original.jpg')
    parser.add_argument('--output', type=Path, default=ROOT/'results')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    img = np.array(Image.open(args.input).convert('RGB'))
    variants = [(1, img)]
    for k in (3, 7, 15, 31, 61):
        filtered = box_blur_fast(img, k)
        Image.fromarray(filtered).save(args.output/f'box_blur_{k:02d}.png')
        variants.append((k, filtered))
    # Pillow yalnızca dosya I/O ve karşılaştırmalı görsel sunumu için kullanılır.
    H, W = img.shape[:2]
    # Aynı koordinatlar: görüntünün merkez çevresinden yakın plan.
    h, w = min(260, H), min(260, W)
    x, y = (H-h)//2, (W-w)//2
    for zoom in (False, True):
        tile_w = 340
        tile_h = 340 if zoom else round(tile_w*H/W)
        canvas = Image.new('RGB', (3*tile_w+80, 2*(tile_h+45)+60), '#f4f6f7')
        draw = ImageDraw.Draw(canvas)
        try:
            font = ImageFont.truetype('DejaVuSans.ttf', 20)
        except OSError:
            font = ImageFont.load_default()
        for idx, (k, arr) in enumerate(variants):
            crop = arr[x:x+h,y:y+w] if zoom else arr
            view = Image.fromarray(crop).resize((tile_w,tile_h), Image.Resampling.NEAREST if zoom else Image.Resampling.BILINEAR)
            left, top = 20+(idx%3)*(tile_w+20), 15+(idx//3)*(tile_h+45)
            draw.text((left,top), 'Original' if k==1 else f'Box Blur {k} x {k}', fill='#18333b',font=font)
            canvas.paste(view,(left,top+28))
        canvas.save(args.output/('comparison_zoom.jpg' if zoom else 'comparison.jpg'), quality=95)
    print(f'Input: {img.shape}; results: {args.output}')

if __name__ == '__main__':
    main()
