//! Text to the model's tokens: byte-pair merges read straight from the mapped file. The published tokenizer.json takes
//! 34 MB on disk and some 200 MB once loaded; these tables are 6 MB and only the pages used come in.
use crate::file::ModelFile;

pub struct Tokenizer<'a> {
    chars: &'a [u32], // pairs: code point, token
    bytes: &'a [u32],
    heads: &'a [u32],
    pairs: &'a [u64],
    added: Vec<(Vec<char>, u32, bool)>, // longest first
    starts: Vec<char>,
    bos: u32,
    eos: u32,
    whole: bool, // merges run over the whole text (Gemma), not over each word with a mark before the first
}

const MARK: char = '\u{2581}'; // a word's start

impl<'a> Tokenizer<'a> {
    pub fn new(file: &'a ModelFile) -> Self {
        let list: serde_json::Value = serde_json::from_slice(file.slice::<u8>("added")).expect("added tokens");
        let mut added: Vec<_> = list.as_array().unwrap().iter()
            .map(|t| (t[0].as_str().unwrap().chars().collect::<Vec<_>>(), t[1].as_u64().unwrap() as u32, t[2].as_bool().unwrap_or(false)))
            .collect();
        added.sort_by_key(|t| std::cmp::Reverse(t.0.len()));
        let mut starts: Vec<char> = added.iter().map(|t| t.0[0]).collect();
        starts.sort_unstable();
        starts.dedup();
        Tokenizer {
            chars: file.slice("chars"), bytes: file.slice("bytes"), heads: file.slice("heads"), pairs: file.slice("pairs"),
            added, starts, bos: file.number("bos") as u32, eos: file.number("eos") as u32, whole: file.header["whole"] == true,
        }
    }

    /// The tokens with the model's own first and last, at most `most`.
    pub fn encode(&self, text: &str, most: usize) -> Vec<u32> {
        let chars: Vec<char> = text.chars().collect();
        let mut out = vec![self.bos];
        let (mut from, mut at) = (0, 0);
        while at < chars.len() && out.len() < most {
            if self.starts.binary_search(&chars[at]).is_ok() {
                if let Some((word, token, left)) = self.added.iter().find(|t| chars[at..].starts_with(&t.0)) {
                    let mut end = at;
                    while *left && end > from && chars[end - 1].is_whitespace() {
                        end -= 1;
                    }
                    self.words(&chars[from..end], &mut out, most);
                    out.push(*token);
                    at += word.len();
                    from = at;
                    continue;
                }
            }
            at += 1;
        }
        self.words(&chars[from..at], &mut out, most);
        out.truncate(most - 1);
        out.push(self.eos);
        out
    }

    /// Plain text: each word with the mark of its start, merged on its own.
    fn words(&self, text: &[char], out: &mut Vec<u32>, most: usize) {
        if text.is_empty() {
            return;
        }
        let mut word = Vec::with_capacity(32);
        if self.whole {
            for &c in text {
                self.push(if c == ' ' { MARK } else { c }, &mut word);
            }
            return self.merge(&mut word, out);
        }
        if text[0] != ' ' && text[0] != MARK {
            self.push(MARK, &mut word);
        }
        for &c in text {
            if out.len() >= most {
                return;
            }
            if c == ' ' || c == MARK {
                self.merge(&mut word, out);
                self.push(MARK, &mut word);
            } else {
                self.push(c, &mut word);
            }
        }
        self.merge(&mut word, out);
    }

    fn push(&self, c: char, word: &mut Vec<u32>) {
        let (mut low, mut high, c32) = (0, self.chars.len() / 2, c as u32);
        while low < high {
            let mid = (low + high) / 2;
            if self.chars[2 * mid] < c32 { low = mid + 1 } else { high = mid }
        }
        if 2 * low < self.chars.len() && self.chars[2 * low] == c32 {
            word.push(self.chars[2 * low + 1]);
        } else {
            word.extend(c.encode_utf8(&mut [0; 4]).bytes().map(|b| self.bytes[b as usize]));
        }
    }

    /// (rank, merged token) of two neighbors.
    fn pair(&self, a: u32, b: u32) -> Option<(u32, u32)> {
        let part = &self.pairs[self.heads[a as usize] as usize..self.heads[a as usize + 1] as usize];
        let at = part.partition_point(|&p| (p >> 40) < b as u64);
        part.get(at).filter(|&&p| p >> 40 == b as u64).map(|&p| ((p >> 18) as u32 & 0x3f_ffff, p as u32 & 0x3_ffff))
    }

    /// Lowest rank first, leftmost first, until nothing merges. Long runs without a space (Japanese) go through a
    /// heap, so a message of one long run stays quick.
    fn merge(&self, word: &mut Vec<u32>, out: &mut Vec<u32>) {
        if word.len() > 1 {
            let n = word.len();
            let mut next: Vec<usize> = (1..=n).collect();
            let mut prev: Vec<usize> = (0..n).map(|i| i.wrapping_sub(1)).collect();
            let mut heap = std::collections::BinaryHeap::new();
            let gone = u32::MAX;
            for i in 0..n - 1 {
                if let Some((rank, new)) = self.pair(word[i], word[i + 1]) {
                    heap.push(std::cmp::Reverse((rank, i, word[i], word[i + 1], new)));
                }
            }
            while let Some(std::cmp::Reverse((_, i, a, b, new))) = heap.pop() {
                let j = next[i];
                if word[i] != a || j >= n || word[j] != b {
                    continue; // one of the two merged with another meanwhile
                }
                word[i] = new;
                word[j] = gone;
                next[i] = next[j];
                if next[i] < n {
                    prev[next[i]] = i;
                    if let Some((rank, to)) = self.pair(new, word[next[i]]) {
                        heap.push(std::cmp::Reverse((rank, i, new, word[next[i]], to)));
                    }
                }
                if prev[i] != usize::MAX {
                    let p = prev[i];
                    if let Some((rank, to)) = self.pair(word[p], new) {
                        heap.push(std::cmp::Reverse((rank, p, word[p], new, to)));
                    }
                }
            }
            word.retain(|&t| t != gone);
        }
        out.append(word);
    }
}
