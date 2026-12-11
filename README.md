# HE-FinPlanner

Open-source belief-updating simulator for university enrolment and financial
planning. A partially observable Markov decision process (POMDP) over Low,
Stable and Growth enrolment regimes, delivered as a Streamlit app for finance
and planning teams.

- **Year-by-Year**: update regime beliefs from each year's enrolment signal; entropy gauge; recommended posture.
- **12-Year Simulation**: six planning policies on a shared signal path; action map; two-page PDF board pack.
- **Strategy Comparison**: Monte Carlo comparison of reward and distress years.
- **Calibrate Your Data**: re-estimate the model from a CSV of your institution's enrolment (processed locally).

## Install and run

```bash
git clone https://github.com/ljakaite/he-finplanner.git
cd he-finplanner
python -m pip install -r DEMO/requirements.txt     # Python 3.11 recommended
streamlit run DEMO/app.py                          # opens http://localhost:8501
```

macOS: double-click `Launch FinPlanner.command` (requires `uv`; see `DEMO/README_DEMO.md`).

## Reproduce the published results

```bash
python reproduce.py
```

This loads the bundled parameter cache `DEMO/paper_params.npz` (SHA-256
`049f1708...5c`), runs 500 twelve-year paths per policy with seed 42 and prints
the comparison table and the Post-2022 Shock example (about 20 s).

`EntropyPOMDP.from_paper()` re-runs the calibration from the licensed HESA files.
When those files are absent it falls back to **synthetic** data, so use the
cache (as `reproduce.py` does) to reproduce the article.

## Data

The HESA source data are licensed and not included. The calibrated parameters
are included in `DEMO/paper_params.npz`.

## Citation

See `CITATION.cff`. The underlying model: Schetinin, V. (2026), SSRN preprint
6815243, https://doi.org/10.2139/ssrn.6815243.

## Licence

MIT. See `LICENSE`.

## Support

Livija Jakaite, livija.l.jakaite@beds.ac.uk
