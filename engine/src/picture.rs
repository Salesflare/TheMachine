//! `the-machine-engine smaller <bytes>`: a photo or a screenshot (JPEG, PNG) on stdin, the same one small enough for every provider on stdout, as JPEG. The
//! app starts this for one picture and waits, so a damaged or huge one takes down nothing but itself. It opens no files and
//! no network. The way the camera was held is applied, since the note that says so is not kept.
use image::{codecs::jpeg::JpegEncoder, imageops::FilterType, DynamicImage, GenericImageView, ImageDecoder, ImageReader, Limits, Rgb, RgbImage};
use std::io::{Cursor, Read, Write};

/// The longest side tried, the biggest first: providers look at no more than about 2,000 pixels.
const SIDES: [u32; 4] = [2048, 1536, 1024, 512];
const QUALITY: u8 = 85;
/// Memory one picture may take: 48 million pixels fit, the most a phone's camera makes by default.
const MEMORY: u64 = 200 << 20;
/// Bytes taken in, at most.
const GIVEN: u64 = 64 << 20;

/// The whole command: true when the picture was written.
pub fn command(most: usize) -> bool {
    let mut given = Vec::new();
    if std::io::stdin().lock().take(GIVEN + 1).read_to_end(&mut given).is_err() || given.len() as u64 > GIVEN {
        return false;
    }
    let Some(made) = smaller(&given, most) else { return false };
    let mut out = std::io::stdout().lock();
    out.write_all(&made).and_then(|_| out.flush()).is_ok()
}

fn smaller(given: &[u8], most: usize) -> Option<Vec<u8>> {
    let mut reader = ImageReader::new(Cursor::new(given)).with_guessed_format().ok()?;
    let mut limits = Limits::default();
    limits.max_alloc = Some(MEMORY);
    reader.limits(limits);
    let mut decoder = reader.into_decoder().ok()?;
    let held = decoder.orientation().ok()?;
    let mut whole = DynamicImage::from_decoder(decoder).ok()?;
    if whole.width().max(whole.height()) > SIDES[0] {
        whole = whole.resize(SIDES[0], SIDES[0], FilterType::Triangle); // before it is turned: that takes the memory twice
    }
    whole.apply_orientation(held);
    for side in SIDES {
        let fits = whole.width().max(whole.height()) <= side;
        let plain = on_white(&if fits { whole.clone() } else { whole.resize(side, side, FilterType::Triangle) });
        let mut made = Vec::new();
        plain.write_with_encoder(JpegEncoder::new_with_quality(&mut made, QUALITY)).ok()?;
        if made.len() <= most {
            return Some(made);
        }
    }
    None
}

/// JPEG has no see-through: what was, is white, as a page shows it.
fn on_white(one: &DynamicImage) -> RgbImage {
    if !one.color().has_alpha() {
        return one.to_rgb8();
    }
    RgbImage::from_fn(one.width(), one.height(), |x, y| {
        let [r, g, b, a] = one.get_pixel(x, y).0;
        let over = |c: u8| ((c as u32 * a as u32 + 255 * (255 - a as u32)) / 255) as u8;
        Rgb([over(r), over(g), over(b)])
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use image::{ImageFormat, Rgba, RgbaImage};

    fn noise(wide: u32, high: u32) -> RgbaImage {
        let mut seed = 7u32;
        RgbaImage::from_fn(wide, high, |_, _| {
            seed = seed.wrapping_mul(1664525).wrapping_add(1013904223);
            Rgba([(seed >> 24) as u8, (seed >> 16) as u8, (seed >> 8) as u8, 255])
        })
    }

    fn png(one: &RgbaImage) -> Vec<u8> {
        let mut out = Cursor::new(Vec::new());
        one.write_to(&mut out, ImageFormat::Png).unwrap();
        out.into_inner()
    }

    #[test]
    fn a_big_one_fits_and_keeps_its_shape() {
        let given = png(&noise(3000, 1500));
        assert!(given.len() > 3_700_000);
        let made = smaller(&given, 3_700_000).unwrap();
        assert!(made.len() <= 3_700_000);
        let one = image::load_from_memory(&made).unwrap();
        assert_eq!(one.dimensions(), (2048, 1024));
        let tight = smaller(&given, 300_000).unwrap();
        assert!(tight.len() <= 300_000);
        assert!(smaller(&given, 10).is_none());
    }

    #[test]
    fn what_was_see_through_is_white() {
        let made = smaller(&png(&RgbaImage::from_pixel(64, 64, Rgba([0, 0, 0, 0]))), 100_000).unwrap();
        assert!(image::load_from_memory(&made).unwrap().get_pixel(30, 30).0[0] > 250);
    }

    #[test]
    fn what_is_no_picture_or_takes_too_much_is_refused() {
        assert!(smaller(b"not a picture", 100_000).is_none());
        // kinds that are hardly ever this big: every kind read here is code to keep safe
        assert!(smaller(b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;", 100_000).is_none());
        let mut cut = png(&noise(100, 100));
        cut.truncate(200);
        assert!(smaller(&cut, 100_000).is_none());
        // a few bytes that say 60,000 by 60,000
        let mut huge = png(&noise(1, 1));
        huge[16..20].copy_from_slice(&60_000u32.to_be_bytes());
        huge[20..24].copy_from_slice(&60_000u32.to_be_bytes());
        assert!(smaller(&huge, 100_000).is_none());
    }
}
