"""daysheet.py <folder> <out> [names]: a numbered contact sheet"""
import sys; from day import *; from PIL import Image, ImageDraw, ImageFont
D, out = sys.argv[1:3]; N = [n for n in (sys.argv[3].split(',') if len(sys.argv) > 3 else DAY) if os.path.exists(D + '/' + n + '.npy')]; C = min(6, len(N)); f = ImageFont.truetype('/usr/share/fonts/noto/NotoSans-Regular.ttf', 17); A = list(DAY)
o = Image.new('RGB', (C * 326, -(-len(N) // C) * 304), (248, 247, 243)); d = ImageDraw.Draw(o)
for i, n in enumerate(N):
    a = Image.fromarray(np.load(D + '/' + n + '.npy').clip(0, 255).astype(np.uint8), 'RGBA'); x, y = i % C * 326, i // C * 304; o.paste(a, (x + 3, y), a); d.text((x + 163, y + 284), f'{A.index(n) + 1}. {TITLES[n]}', (70, 70, 66), f, anchor='mm')
o.save(out)
