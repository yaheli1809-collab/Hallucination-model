"""Behavioural measures.

- hallucination rate: share of "heard" answers on trials with no tone
- d': how well the participant tells tone from silence
- c: how ready the participant is to answer "heard"

Owner: Omer
"""


def hallucination_rate(trials, answers):
    raise NotImplementedError


def d_prime_and_c(trials, answers):
    raise NotImplementedError
