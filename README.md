# Youth careers 2026–2027

[![tests](https://github.com/lunganlungpg/youth-careers/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-careers/actions/workflows/tests.yml)

Jobs, skills and wishes of young workers in 2026–2027, in India and the world: which jobs grow, what employers look for and what AI has to do with it.

![Left: 217 million jobs created, 128 million displaced, 89 million net by 2032. Right: a line of combinations that all give a gap of 19%](figures/jobs_and_gap.svg)

*Left: what employers expect worldwide. Right: young workers in the US jobs most exposed to AI are 19% behind other young workers. Every point on the line gives that same gap, so the gap alone does not say how many jobs were lost.*

## In short

| figure | check |
| --- | --- |
| Employers expect 217 million new and 128 million lost jobs by 2032 | confirmed |
| Employment of 22 to 25-year-olds in the US jobs most exposed to AI is 19% lower than if it had kept pace with other jobs | corrected |
| 23% of employers see a degree as a top way to judge skills, down from 45% in 2023 | confirmed |
| 81% of young Indians would take a dull job that pays well | confirmed |
| 51% of young Indians prefer working fully in an office, 13% fully remote | confirmed |

Of the 23 figures in [`data/claims.csv`](data/claims.csv), 13 were confirmed, 1 was corrected and 9 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 30 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-careers.git
cd youth-careers
pip install -e .
```

```python
import youthcareers as ys

print(f"gap: {ys.relative_gap(100, 89.1, 100, 110):.0%}")

net, churn = ys.job_change(217, 128, 1500)
print(f"net {net:.0%}, churn {churn:.0%} of 1.5 billion jobs")

low, high = ys.difference(0.25, 14384, 0.21, 8211)
print(f"Gen Z minus Millennials: {100 * low:.1f} to {100 * high:.1f} points")
```

```text
gap: -19%
net 6%, churn 23% of 1.5 billion jobs
Gen Z minus Millennials: 2.9 to 5.1 points
```

| file | contents |
| --- | --- |
| [`labour.py`](src/youthcareers/labour.py) | jobs created and lost, relative gap |
| [`proportions.py`](src/youthcareers/proportions.py) | intervals, sample size, difference of two groups |
| [`claims.py`](src/youthcareers/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthcareers). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 9 key figures were not checked.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
