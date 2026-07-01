# Active Directory Attack Path Analyzer — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Advanced Cybersecurity · Project 2.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🛡️ **Defensive & self-contained.** The core task runs offline on the included synthetic data (or a bundled local app on `127.0.0.1`) — no live targets, cloud, or network needed, and **no answer key ships**. All techniques are for **authorized testing on the provided material only**. The named heavy tool is a **stretch goal**.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Active Directory Attack Path Analyzer

Analyse an Active Directory environment to discover privilege-escalation paths from low-privilege users to Domain Admin.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python analyze.py --data ../dataset
```

## Project structure

```
adanalyzer/
  __init__.py        # public API
  loader.py          # load CSV data
  graph.py           # build directed permission graph
  pathfinder.py      # find attack paths to admin nodes
  risk.py            # score and rank paths
analyze.py           # CLI entry point
tests/
  test_adanalyzer.py # starter tests
```

## Tests

```bash
pytest tests/ -v
```

## License

MIT — see LICENSE.
