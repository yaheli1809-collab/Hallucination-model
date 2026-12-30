"""Tests for agent.py. Run with: pytest"""

import numpy as np
import pytest

from agent import Agent


def make_test_trials(n_clear=150, n_absent=150):
    """A simple sequence: clear tones first (learning), then no tones (test)."""
    return np.concatenate([np.ones(n_clear), np.zeros(n_absent)])


# --- Sanity checks -----------------------------------------------------------

def test_output_shape_and_values():
    trials = make_test_trials()
    answers = Agent(w=0.3, noise_sd=0.3, seed=0).run(trials)
    assert answers.shape == trials.shape
    assert set(np.unique(answers)) <= {0, 1}


def test_no_expectation_no_noise_answers_follow_the_tone():
    """w = 0 and perfect senses: the agent hears exactly the tones that are there."""
    trials = np.array([0, 1, 0, 0.8, 0.2, 1])
    answers = Agent(w=0, noise_sd=0, seed=0).run(trials)
    assert np.array_equal(answers, (trials > 0.5).astype(int))


def test_no_expectation_means_no_hallucinations_without_noise():
    trials = make_test_trials()
    answers = Agent(w=0, noise_sd=0, seed=0).run(trials)
    assert answers[trials == 0].sum() == 0


def test_only_expectation_ignores_the_tone():
    """w = 1 and an initial expectation of 0: the agent never hears anything."""
    trials = make_test_trials()
    answers = Agent(w=1, noise_sd=0.3, initial_expectation=0, seed=0).run(trials)
    assert answers.sum() == 0


def test_expectation_learns_from_clear_tones():
    trials = make_test_trials()
    agent = Agent(w=0.3, noise_sd=0.1, seed=0)
    agent.run(trials)
    # After the clear-tone phase the expectation should be high.
    assert agent.expectations[149] > 0.9


def test_hallucinations_increase_with_w():
    """The core claim of the model: more weight on expectation -> more hallucinations.

    The test phase mixes absent, weak and clear tones, as in Powers et al. (2017).
    With absent tones only, the expectation fades within a few trials for every w,
    so the groups would no longer differ.
    """
    rng = np.random.default_rng(0)
    trials = np.concatenate([np.ones(60), rng.choice([0, 0.5, 1], 240, p=[0.4, 0.3, 0.3])])
    absent = trials == 0
    absent[:60] = False

    rates = []
    for w in [0.0, 0.3, 0.6]:
        per_seed = [Agent(w=w, noise_sd=0.5, seed=s).run(trials)[absent].mean()
                    for s in range(30)]
        rates.append(np.mean(per_seed))
    assert rates[0] < rates[1] < rates[2]


def test_same_seed_gives_same_answers():
    trials = make_test_trials()
    a = Agent(w=0.4, noise_sd=0.5, seed=42).run(trials)
    b = Agent(w=0.4, noise_sd=0.5, seed=42).run(trials)
    assert np.array_equal(a, b)


# --- Bad input ---------------------------------------------------------------

@pytest.mark.parametrize("kwargs", [
    {"w": -0.1, "noise_sd": 0.5},
    {"w": 1.5, "noise_sd": 0.5},
    {"w": 0.5, "noise_sd": -1},
    {"w": 0.5, "noise_sd": 0.5, "learning_rate": 0},
    {"w": 0.5, "noise_sd": 0.5, "learning_rate": 2},
    {"w": 0.5, "noise_sd": 0.5, "initial_expectation": 1.5},
])
def test_bad_parameters_raise(kwargs):
    with pytest.raises(ValueError):
        Agent(**kwargs)


@pytest.mark.parametrize("trials", [
    [],                      # empty
    [[0, 1], [1, 0]],        # 2-D
    [0, 1, np.nan],          # NaN
    [0, -1, 1],              # negative tone
])
def test_bad_trials_raise(trials):
    with pytest.raises(ValueError):
        Agent(w=0.5, noise_sd=0.5).run(trials)
