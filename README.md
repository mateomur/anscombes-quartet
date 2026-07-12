# Anscombe's Quartet — Why You Should Always Visualize Your Data

Part of my **Statistics in Python** series on LinkedIn, based on DataCamp's *Introduction to Statistics in Python* course.

## The problem

A correlation coefficient of r = 0.82 sounds informative. But what if four completely different datasets all share the same r, the same mean, and the same variance?

That's Anscombe's Quartet — four datasets constructed in 1973 by statistician Francis Anscombe to demonstrate exactly this point. The numbers look identical in a summary table. The scatter plots tell four completely different stories.

## Visuals

**PNG 1 — Scatter plots**

![Anscombe's Quartet scatter plots](png1_scatter.png)

**PNG 2 — Summary statistics table**

![Summary statistics comparison](png2_stats_table.png)

## What the data shows

| Dataset | mean(x) | mean(y) | var(x) | var(y) | Pearson r |
|---------|---------|---------|--------|--------|-----------|
| I       | 9.00    | 7.50    | 11.00  | 4.12   | 0.8162    |
| II      | 9.00    | 7.50    | 11.00  | 4.13   | 0.8162    |
| III     | 9.00    | 7.50    | 11.00  | 4.12   | 0.8162    |
| IV      | 9.00    | 7.50    | 11.00  | 4.12   | 0.8165    |

Nearly identical across the board. Yet Dataset II is a perfect curve, Dataset III has a single outlier pulling the line, and Dataset IV is a vertical cluster with one leverage point doing all the work.

## Run it yourself

```bash
git clone https://github.com/mateomur/anscombes-quartet
cd anscombes-quartet
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python anscombes_quartet.py
```

Both PNGs will be saved in the same directory.

## Stack

- Python 3
- matplotlib
- numpy

## Series

| Post | Topic | Repo |
|------|-------|------|
| 1 | Law of Large Numbers vs CLT | [lln-vs-clt-simulation](https://github.com/mateomur/lln-vs-clt-simulation) |
| 2 | Sampling with/without replacement | [sampling-replacement](https://github.com/mateomur/sampling-replacement) |
| 3 | Quartiles, IQR & Outlier Detection | [iqr-outlier-detection](https://github.com/mateomur/iqr-outlier-detection) |
| 4 | Poisson Distribution & Fraud Detection | [poisson-fraud-detection](https://github.com/mateomur/poisson-fraud-detection) |
| 5 | Anscombe's Quartet | ← you are here |

---

*Based on DataCamp's [Introduction to Statistics in Python](https://www.datacamp.com/courses/introduction-to-statistics-in-python) course.*