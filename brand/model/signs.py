"""The loose signs around him (stars, rays) are flat and are not modelled: they are lifted from the original picture as they are, every part that is not him."""
import os
import cv2, numpy as np
from PIL import Image
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'originals', '')
# picture, pictures a unit, and where its corner lies on the 320 by 268 canvas
ORI = dict(yes=(SRC + 'thumbs-up.webp', .54, 34.5, 24.2), done=(SRC + 'done.webp', 0.5990, 35.99, -4.54))
def lay(a, k, x, y, S):
    a = a.astype(np.float32); a[..., :3] *= a[..., 3:] / 255; n = 1
    while k * S * n < .5: n *= 2
    b = cv2.warpAffine(a, np.array([[k * S, 0, x * S + (k * S - 1) / 2], [0, k * S, y * S + (k * S - 1) / 2]], np.float32), (round(320 * S), round(268 * S)), flags=cv2.INTER_CUBIC if k * S > 1 else cv2.INTER_AREA)
    return b
def plain(b): al = np.clip(b[..., 3:], 0, 255); o = b.copy(); o[..., :3] = b[..., :3] * 255 / np.maximum(al, 1); o[..., 3:] = al; return np.clip(o, 0, 255).round().astype(np.uint8)
def original(n, S): f, *p = ORI[n]; return plain(lay(np.asarray(Image.open(f).convert('RGBA')), *p, S))
def signs(n, S):
    f, *p = ORI[n]; a = np.asarray(Image.open(f).convert('RGBA')).copy(); k, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 8).astype(np.uint8), connectivity=8)
    a[l == 1 + st[1:, 4].argmax()] = 0; return lay(a, *p, S)
def add(img, n):
    a = np.asarray(img).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; s = signs(n, a.shape[1] / 320); return Image.fromarray(plain(s + a * (1 - s[..., 3:] / 255)), 'RGBA')
