"""A cut-out picture as a sticker: one even, rounded white outline without holes, and a soft shadow. The robot widget on
Android has its pictures from it (mobile/README.md). Needs numpy, scipy and Pillow.

    python3 scripts/sticker.py in.webp out.webp [outline]

Sizes are in parts of the picture's width of 192, so it fits a picture of any size. outline 0: the shadow only."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as N

ROOM = 16      # free on every side of the 192, for the outline and the shadow
OUTLINE = 5.5
JOIN = 8       # gaps up to about twice this and the outline are closed: between arm and body, between rays


def shape(alpha, unit, outline=OUTLINE, join=JOIN):
    """The white shape's own alpha, 0 to 1: everything that is there, joined, its holes filled, and then a broad even edge."""
    solid = N.label(alpha > .35)
    sizes = N.sum(alpha > .35, solid[0], range(solid[1] + 1)); keep = sizes > (1.2 * unit) ** 2; keep[0] = False  # no specks
    solid = keep[solid[0]]
    wide = N.binary_fill_holes(N.distance_transform_edt(~solid) <= (outline + join) * unit)
    wide = np.pad(wide, 4)
    inside = N.distance_transform_edt(wide)[4:-4, 4:-4]
    line = N.binary_fill_holes(inside > join * unit)
    round_ = 1.5 * unit  # its corners a little rounder, and its edge smooth
    return np.clip((N.gaussian_filter(line.astype(float), round_) - .5) * round_ * 2.507 + .5, 0, 1)


def over(a, b):
    """b on a, both with alpha not multiplied."""
    al = b[..., 3:] + a[..., 3:] * (1 - b[..., 3:])
    return np.dstack([(b[..., :3] * b[..., 3:] + a[..., :3] * a[..., 3:] * (1 - b[..., 3:])) / np.maximum(al, 1e-6), al])


def flat(alpha, color):
    return np.dstack([np.full((*alpha.shape, 3), np.array(color) / 255.), alpha])


def sticker(im, width=576, outline=OUTLINE):
    """RGBA at [width] for the 192, with ROOM more on every side."""
    unit = width / 192
    im = im.convert('RGBA'); h = round(width * im.height / im.width); pad = round(ROOM * unit)
    a = np.asarray(im).astype(np.float32) / 255; a = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]])
    a = np.dstack([np.asarray(Image.fromarray(a[..., k]).resize((width, h), Image.LANCZOS)) for k in range(4)]).clip(0, 1)
    a[..., :3] = (a[..., :3] / np.maximum(a[..., 3:], 1e-3)).clip(0, 1)
    art = np.pad(a, ((pad, pad), (pad, pad), (0, 0)))
    body = shape(art[..., 3], unit, outline) if outline else art[..., 3]
    low = N.shift(body, (2.2 * unit, 0), order=1)
    soft = N.gaussian_filter(low, 2.6 * unit) * .34 + N.gaussian_filter(body, .8 * unit) * .16
    if not outline: soft = N.gaussian_filter(low, 2.6 * unit) * .5 + N.gaussian_filter(body, .9 * unit) * .3
    out = flat(soft.clip(0, 1), (20, 22, 30))
    if outline: out = over(out, flat(body, (255, 255, 255)))
    return Image.fromarray((over(out, art) * 255).round().astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    sticker(Image.open(sys.argv[1]), outline=float(sys.argv[3]) if len(sys.argv) > 3 else OUTLINE).save(sys.argv[2], quality=92, method=6)
