# sheet.py out.jpg files... : labelled contact sheet, 6 across, 300px cells
import sys
from PIL import Image, ImageDraw
fs = sys.argv[2:]; W = 300; cols = 6; rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * W, rows * (W + 18)), 'white'); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    try: im = Image.open(f).convert('RGB'); im.thumbnail((W - 4, W - 4))
    except Exception: continue
    x, y = (i % cols) * W, (i // cols) * (W + 18); S.paste(im, (x + 2, y + 2)); d.text((x + 3, y + W), f.split('/')[-1][:44], fill='black')
S.save(sys.argv[1], quality=70)
