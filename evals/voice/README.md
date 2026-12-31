# Voice to text eval

How well the models that can run on a Machine write down what is said, next to `gpt-4o-transcribe` on Azure: words wrong, whole parts
left out, time and memory. Measured 2026-12-30 on a 16-core x86-64 server, 4 threads each, partly side by side.

- **People**: 150 clips, one sentence each, from FLEURS (Google, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
  [google/fleurs](https://huggingface.co/datasets/google/fleurs)). The clips aren't in this repository.
- **Messages**: 60 made-up voice messages of three sentences in one computer voice each (Piper), with pauses of 0.3 to 1 s.
- **A long recording**: 30 made-up minutes, four voices, English and Dutch, noise, and silences of up to 2 minutes; and 10 minutes of noise only.

Words wrong (signs for Chinese, Japanese and Korean), with a number in digits counted as right; in brackets the clips with a part of 4 words
or 8 signs or more left out:

| | gpt-4o-transcribe | TinyASR, cut at pauses | faster-whisper small |
|---|---|---|---|
| Messages, English | 1.8% (0 of 30) | 5.0% (0) | 3.8% (0) |
| Messages, Dutch | 5.5% (1 of 30) | 10.8% (0) | 15.4% (0) |
| People, English | 4.3% (0 of 25) | 11.3% (2) | 7.2% (0) |
| People, Dutch | 6.9% (0 of 50) | 14.1% (0) | 21.7% (0) |
| People, Chinese | not measured | 10.9% (1 of 25) | 19.5% (1) |
| People, Japanese | not measured | 7.5% (0 of 25) | 13.1% (0) |
| People, Korean | not measured | 6.4% (1 of 25) | 5.9% (1) |
| Middle clip | 1.2 to 1.4 s | 0.3 to 0.9 s | 4.7 to 6.0 s |

The part counted as left out in Chinese and in Korean is a name in Latin letters, in brackets in the reference, that nobody says.

The long recording. The two whisper models got pieces of 30 seconds at most, and so did TinyASR in the second column:

| | TinyASR, cut at pauses | TinyASR, 30 s pieces | small | base |
|---|---|---|---|---|
| Words missed, English | 4.5% | 9.9% | 15.9% | 9.2% |
| Words missed, Dutch | 8.4% | 16.5% | 26.8% | 31.3% |
| Sentences mostly lost, of 121 | 0 | 8 | 19 | 10 |
| Time | 37 s | 32 s | 399 s | 241 s |
| Peak memory | 148 MB | 214 MB | 594 MB | 433 MB |
| Pieces with text in 10 minutes of noise | 0 | 0 | 0 | 1 |

Not measured: a real long recording, and real messages of more than one sentence (FLEURS doesn't say who speaks).

Model packs with bytes changed or cut off (90 of them) ended in an error, no start or a text, never in a crash or a hang.

## On a key of your own (`voice_own`), 2026-12-31

24 made-up messages of three sentences (Piper, one voice per language, 3.4 minutes), through the app's own `voice_transcribe` on a desktop. No
part was left out, and Azure was asked 24 times, so the check never had to ask again. Words wrong, a number in digits counted as wrong:

| | Azure, with TinyASR as the check | TinyASR alone |
|---|---|---|
| English | 0 of 285 | 1 of 285 (0.4%) |
| Dutch | 9 of 283 (3.2%) | 17 of 283 (6.0%) |
| Middle clip, English and Dutch | 1.5 and 1.2 s | 0.3 and 0.7 s |

Clear computer voices without noise, so real speech does worse: see the people above.
