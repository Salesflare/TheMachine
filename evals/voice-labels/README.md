# Voice labels eval

How well `machine/voice/voice_labels_worker.py` tells the owner ("You") and other people apart in Listen all day pieces, and what
it costs the Machine. `run.py` builds 60 synthetic conversations from mini LibriSpeech dev-clean-2 (public read
speech, CC BY 4.0; 26 speakers, no one connected to The Machine) with known turns:

- an owner, whose profile comes from three short clips of their own (6 to 14 s each), as Voice input clips would give it;
- one to three other people, 4 dB quieter than the owner (further from the watch);
- 2 to 3 minutes of turns from 1 to 14 s with 0.15 to 0.7 s pauses, and noise 20 dB below the speech;
- labeled 30 s at a time, as the watch sends them, with the piece's other voices carried from chunk to chunk.

Speakers are split in two halves: thresholds are tuned on the 24 dev conversations (`grid`) and reported once on the
36 test conversations, whose speakers the tuning never saw. A turn counts as right when the label covering most of it
is its speaker's (other people mapped to the labels that fit them best).

    systemd-run --user --scope -p MemoryMax=4G nice -n 19 <data>/voice/env/bin/python evals/voice-labels/run.py \
        --model <speaker model .onnx> --data <folder> grid
    ... run.py --model <speaker model .onnx> --data <folder> test

## Results (2026-12-21, desktop, 8 cores, under a 2-core quota)

Test split: 36 conversations, 1.6 hours, 1,228 turns, speakers the tuning never saw.

| Model (thresholds from the dev grid) | Turns right | You or not | You precision | You recall | CPU per audio hour | Memory |
|---|---|---|---|---|---|---|
| **WeSpeaker ResNet34-LM** (0.4 / 0.3), shipped | **92.6%** | 93.9% | 92.0% | 93.6% | 925 s (0.26 of a core while listening) | 175 MB |
| WeSpeaker CAM++-LM (0.4 / 0.25) | 89.9% | 92.9% | 89.5% | 94.2% | 742 s (0.21) | 164 MB |
| ResNet34-LM, test audio through another microphone (250 Hz to 4 kHz, tilted), profile from the clean clips | 80.5% | 85.3% | 94.2% | 69.3% | 866 s | |

Both tied on the dev split (93.8%); ResNet34 held up better on new speakers. With a different microphone the owner
is missed more often (recall 69%) but rarely mistaken for someone else (precision 94%), so a profile learned from a
laptop or desktop mic and heard through a watch leaves more of the owner's turns as "Speaker n" rather than giving
others' words to the owner. The 3D-Speaker CAM++ models in the same collection expect differently scaled input and
were not compared. Memory is the labeling alone; `run.py` itself peaks near 1 GB because it holds the whole set. The
Machine's worker measured 150 MB resident and 1 GB of address space, under its 2 GB cap.
