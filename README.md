# dependabot-demo

Minimal disposable Python project used in the **"Let Dependabot Handle Your Dependency Updates"** YouTube demonstration.

## What it does

`app.py` uses [`humanize`](https://pypi.org/project/humanize/) to format backup job transfer sizes and durations into operator-readable strings.

`requirements.txt` pins `humanize==4.16.0` (which has zero known security advisories) so that Dependabot version updates opens a genuine pull request to the newer release (`4.17.0` as of December 2026) without introducing a vulnerable dependency.

## Local quick start

Requires Python 3.11 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
python -m unittest discover -s tests -v
```

On macOS or Linux, activate with `source .venv/bin/activate`.

## Repository automation

- `.github/dependabot.yml` configures weekly Dependabot version updates for `pip` (`requirements.txt`) and `github-actions` (`.github/workflows/test.yml`).
- `.github/workflows/test.yml` runs the unit test suite on pushes and pull requests to `main` with `permissions: contents: read` and no secrets.
