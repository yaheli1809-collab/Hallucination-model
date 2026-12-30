"""The virtual participant ("virtual brain").

On each trial the agent combines the tone with its expectation and adds sensory noise
(percept = w * expectation + (1 - w) * tone + noise), answers "heard" if the percept
passes a threshold, and updates its expectation toward its answer (Rescorla-Wagner).
The noise is added after the weighting, so changing w changes only the balance between
expectation and tone, not the amount of noise.

Assumptions:
- A cue appears on every trial, so the agent keeps one expectation of a tone after it.
- The agent learns from its own answer, since it never sees the true tone.
"""

import numpy as np


class Agent:
    def __init__(self, w, noise_sd, learning_rate=0.1, threshold=0.5,
                 initial_expectation=0.5, seed=None):
        """
        w                   : weight of expectation, 0 (senses only) to 1 (expectation only)
        noise_sd            : SD of the sensory noise, 0 = perfect senses
        learning_rate       : how fast the expectation moves, in (0, 1]
        threshold           : the percept must pass it for the answer "heard"
        initial_expectation : expectation before the first trial, in [0, 1]
        seed                : random seed, for repeatable runs
        """
        if not 0 <= w <= 1:
            raise ValueError(f"w must be between 0 and 1, got {w}")
        if noise_sd < 0:
            raise ValueError(f"noise_sd must be 0 or more, got {noise_sd}")
        if not 0 < learning_rate <= 1:
            raise ValueError(f"learning_rate must be in (0, 1], got {learning_rate}")
        if not 0 <= initial_expectation <= 1:
            raise ValueError(
                f"initial_expectation must be between 0 and 1, got {initial_expectation}")

        self.w = float(w)
        self.noise_sd = float(noise_sd)
        self.learning_rate = float(learning_rate)
        self.threshold = float(threshold)
        self.initial_expectation = float(initial_expectation)
        self.rng = np.random.default_rng(seed)

        # Filled by run(), for plots and checks.
        self.expectations = None
        self.percepts = None
        self.answers = None

    def run(self, trials):
        """Run the agent on a sequence of tone strengths. Returns 0/1 answers, one per trial."""
        trials = _check_trials(trials)
        n = len(trials)

        expectations = np.empty(n)  # expectation before each trial
        percepts = np.empty(n)
        answers = np.empty(n, dtype=int)

        expectation = self.initial_expectation
        noise = self.rng.normal(0.0, self.noise_sd, n) if self.noise_sd > 0 else np.zeros(n)

        for t in range(n):
            percept = self.w * expectation + (1 - self.w) * trials[t] + noise[t]
            answer = int(percept > self.threshold)

            expectations[t] = expectation
            percepts[t] = percept
            answers[t] = answer

            expectation += self.learning_rate * (answer - expectation)

        self.expectations = expectations
        self.percepts = percepts
        self.answers = answers
        return answers


def _check_trials(trials):
    """Return trials as a 1-D float array, or raise ValueError if they are invalid."""
    arr = np.asarray(trials, dtype=float)
    if arr.ndim != 1:
        raise ValueError(f"trials must be a 1-D sequence, got shape {arr.shape}")
    if arr.size == 0:
        raise ValueError("trials is empty")
    if not np.all(np.isfinite(arr)):
        raise ValueError("trials contains NaN or infinite values")
    if np.any(arr < 0):
        raise ValueError("tone strengths cannot be negative")
    return arr
