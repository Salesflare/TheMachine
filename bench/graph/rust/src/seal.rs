//! message_seal.py's MC1 values: SHAKE256 keystream, keyed BLAKE2b tag. The keys come from the caller's memory and stay
//! in this process's; nothing here reads or writes a key file.
use sha3::Shake256;
use sha3::digest::{ExtendableOutput, Update, XofReader};

const MAGIC: &[u8] = b"\x00\xffMC1\x00";
const NONCE: usize = 16;
const TAG: usize = 16;

pub struct Keys {
    pub enc: Vec<u8>,
    pub mac: Vec<u8>,
}

impl Keys {
    fn xor(&self, nonce: &[u8], data: &mut [u8]) {
        let mut state = Shake256::default();
        state.update(&self.enc);
        state.update(nonce);
        let mut reader = state.finalize_xof();
        let mut block = [0u8; 136];
        for chunk in data.chunks_mut(136) {
            reader.read(&mut block[..chunk.len()]);
            chunk.iter_mut().zip(block).for_each(|(d, k)| *d ^= k);
        }
    }

    fn tag(&self, nonce: &[u8], sealed: &[u8]) -> blake2b_simd::Hash {
        blake2b_simd::Params::new().hash_length(TAG).key(&self.mac).to_state().update(MAGIC).update(nonce).update(sealed).finalize()
    }

    /// The text of a sealed value; None when it is no MC1 value or its tag is wrong (the caller lets Python say why).
    pub fn open(&self, value: &[u8]) -> Option<String> {
        let rest = value.strip_prefix(MAGIC)?;
        if rest.len() < NONCE + TAG {
            return None;
        }
        let (nonce, rest) = rest.split_at(NONCE);
        let (sealed, tag) = rest.split_at(rest.len() - TAG);
        if self.tag(nonce, sealed) != *tag {
            return None; // blake2b_simd compares in constant time
        }
        let mut data = sealed.to_vec();
        self.xor(nonce, &mut data);
        String::from_utf8(data).ok()
    }

    pub fn seal(&self, text: &str) -> Option<Vec<u8>> {
        let mut nonce = [0u8; NONCE];
        getrandom::fill(&mut nonce).ok()?;
        let mut data = text.as_bytes().to_vec();
        self.xor(&nonce, &mut data);
        let tag = self.tag(&nonce, &data);
        Some([MAGIC, &nonce, &data, tag.as_bytes()].concat())
    }
}
