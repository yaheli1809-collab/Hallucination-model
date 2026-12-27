"""Builds the conditioned-hallucinations task (Powers et al., 2017).

Each trial shows a visual cue. After it comes a tone (at some strength) or no tone,
always inside background noise. Early blocks have mostly clear tones, so the cue
predicts the tone. Later blocks have weaker tones and more trials with no tone.

Owner: Yahli
"""


def make_trials(n_blocks=12, trials_per_block=30, seed=None):
    """Return the trial sequence.

    TODO: decide the tone strength and the share of no-tone trials in each block.
    Returns: an array of tone strengths, one per trial (0 = no tone).
    """
    raise NotImplementedError
