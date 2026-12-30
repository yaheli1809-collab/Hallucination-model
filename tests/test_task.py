"""Tests for task.py."""

import numpy as np

from task import BLOCK_COUNTS, TONE_STRENGTHS, make_trials


def test_length():
    # 12 blocks of 30 trials, as in Powers et al.
    assert len(make_trials(seed=1)) == 360


def test_every_block_has_30_trials():
    assert np.shape(BLOCK_COUNTS) == (12, 4)
    assert np.all(np.sum(BLOCK_COUNTS, axis=1) == 30)


def test_each_block_has_the_right_number_of_each_strength():
    blocks = make_trials(seed=1).reshape(12, 30)  # one row per block
    for block, counts in zip(blocks, BLOCK_COUNTS):
        assert [np.sum(block == s) for s in TONE_STRENGTHS] == counts


def test_all_strengths_appear_and_no_others():
    assert set(make_trials(seed=1)) == set(TONE_STRENGTHS)


def test_same_seed_gives_same_trials():
    assert np.array_equal(make_trials(seed=1), make_trials(seed=1))


def test_different_seeds_give_different_trials():
    assert not np.array_equal(make_trials(seed=1), make_trials(seed=2))


def test_trials_are_shuffled_inside_a_block():
    # Without shuffling, every block would be sorted from no tone to clear.
    last_block = make_trials(seed=1)[-30:]
    assert not np.array_equal(last_block, np.sort(last_block))


def test_tones_are_heard_25_50_75_percent_without_expectation():
    noise = np.random.default_rng(0).normal(0, 0.5, 100_000)
    heard = [np.mean(strength + noise > 0.5) for strength in TONE_STRENGTHS[1:]]
    assert np.allclose(heard, [0.25, 0.50, 0.75], atol=0.01)
