"""The virtual participant ("virtual brain").

On each trial it:
1. senses the tone plus noise,
2. combines that with its expectation: percept = w * expectation + (1 - w) * sensed,
3. answers "heard" if the percept passes a threshold,
4. updates its expectation from what happened (Rescorla-Wagner learning).

Owner: Omer
"""


class Agent:
    def __init__(self, w, noise_sd, learning_rate=0.1, threshold=0.5, seed=None):
        """w: weight of expectation (0 to 1). noise_sd: sensory noise."""
        raise NotImplementedError

    def run(self, trials):
        """Run the agent through a trial sequence. Returns 0/1 answers, one per trial."""
        raise NotImplementedError
