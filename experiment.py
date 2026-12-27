"""Runs the three virtual groups: healthy, schizophrenia (high w), noisy senses.

Each participant gets their own w and noise, drawn around the group's mean.

Owner: Yahli
"""

GROUPS = {
    # TODO: final values to be decided.
    "healthy": {"w_mean": 0.2, "noise_sd": 0.5},
    "schizophrenia": {"w_mean": 0.4, "noise_sd": 0.5},
    "noisy_senses": {"w_mean": 0.2, "noise_sd": 1.0},
}


def run_group(name, n_participants=30, seed=None):
    """Return the trials and answers of every participant in one group."""
    raise NotImplementedError
