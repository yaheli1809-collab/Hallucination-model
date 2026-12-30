"""Builds the conditioned-hallucinations task (Powers et al., 2017).

Each trial shows a visual cue. After it comes a tone (at some strength) or no tone.
The first block has mostly clear tones, so the cue predicts the tone. Later blocks
have more weak tones and more trials with no tone.
"""

import numpy as np

# Tone strengths: no tone, weak, medium, clear.
# With w=0, noise_sd=0.5 and threshold=0.5 the tones are heard 25%, 50% and 75% of the time.
TONE_STRENGTHS = [0.0, 0.16, 0.50, 0.84]

# Number of trials of each strength (same order as above), one row per block.
# Source: the data of Powers et al. (2017), ModelDB record 229278.
BLOCK_COUNTS = [
    [2, 1, 1, 26],
    [8, 4, 4, 14],
    [11, 5, 6, 8],
    [12, 7, 6, 5],
    [13, 7, 6, 4],
    [14, 6, 7, 3],
    [14, 7, 7, 2],
    [14, 7, 7, 2],
    [14, 7, 7, 2],
    [14, 7, 7, 2],
    [14, 7, 7, 2],
    [14, 7, 7, 2],
]


def make_trials(seed=None):
    """Return the trial sequence: 12 blocks of 30 trials.

    The order of the trials inside each block is random.
    seed: the same seed always gives the same sequence.
    Returns: an array of 360 tone strengths, one per trial (0 = no tone).
    """
    rng = np.random.default_rng(seed)

    blocks = []
    for counts in BLOCK_COUNTS:
        block = np.repeat(TONE_STRENGTHS, counts)
        rng.shuffle(block)
        blocks.append(block)

    return np.concatenate(blocks)
