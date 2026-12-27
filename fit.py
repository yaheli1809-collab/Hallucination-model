"""The tool: estimate a participant's weight of expectation (w) from their answers.

Input: the trial sequence and the participant's 0/1 answers.
Output: estimated w, the measures, and which explanation fits better
(strong expectation or noisy senses).

Must reject bad input with a clear error (empty input, values other than 0/1,
lists of different lengths, too few trials).

Owner: Omer
"""


def estimate_w(trials, answers):
    raise NotImplementedError
