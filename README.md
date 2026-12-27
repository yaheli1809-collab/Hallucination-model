# A Computational Model of Auditory Hallucinations in Schizophrenia

Final project – Computational Neuroscience and Data Analysis.
Authors: Yahli Avraham, Omer Afik.

## Idea

Perception combines what the brain expects with what the senses report:

    percept = w * expectation + (1 - w) * senses

When the weight of expectation (`w`) is too high, the brain "hears" a tone that is not there.
We simulate the conditioned-hallucinations task of Powers, Mathys & Corlett (2017, *Science*)
on virtual participants, and build a tool that estimates `w` from a participant's yes/no answers.

## Project structure

| File | Role |
| --- | --- |
| `task.py` | Builds the experiment: trial sequence, tone strength, noise |
| `agent.py` | The virtual brain: learns an expectation, combines it with the senses, answers |
| `experiment.py` | Runs the three groups: healthy, schizophrenia (high `w`), noisy senses |
| `measures.py` | Hallucination rate, d' and c |
| `fit.py` | The tool: estimates `w` from a participant's answers |
| `plots.py` | Figures for the report and the presentation |
| `main.py` | Runs everything end to end |
| `tests/` | Tests for each module |

## How to run

```bash
pip install -r requirements.txt
python main.py          # run the full pipeline
pytest                  # run the tests
```

## Status

Work in progress. See the work plan in the project document.

## References

- Powers, A. R., Mathys, C., & Corlett, P. R. (2017). Pavlovian conditioning–induced hallucinations result from overweighting of perceptual priors. *Science*, 357(6351), 596–600.
- Corlett, P. R., et al. (2019). Hallucinations and strong priors. *Trends in Cognitive Sciences*, 23(2), 114–127.
- Sterzer, P., et al. (2018). The predictive coding account of psychosis. *Biological Psychiatry*, 84(9), 634–643.
- Mathys, C., et al. (2011). A Bayesian foundation for individual learning under uncertainty. *Frontiers in Human Neuroscience*, 5, 39.
