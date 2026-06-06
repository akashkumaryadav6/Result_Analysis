**BCA Result Analysis**

Simple Dash app to visualize semester and student results for the BCA cohort.

**Quick Start**
- **Setup:** create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

- **Run (development):**

```powershell
python app.py
```

- **Run (production, example using Waitress):**

```powershell
pip install waitress
waitress-serve --listen=*:8080 app:app.server
```

**Security & Hardening**
- **Disable debug:** ensure `app.run(debug=True)` is not used in production — set `debug=False` or run via a WSGI server. See `app.py`.
- **Dependency audit:** run a dependency scanner and fix vulnerable packages:

```powershell
pip install pip-audit
pip-audit
```

- **Git hygiene:** add `.venv/` to `.gitignore` and avoid committing secrets; rotate any credentials if accidentally exposed.

**Files**
- `app.py`: Dash application entrypoint.
- `requirements.txt`: Python dependencies (UTF-8, pip format).

If you want, I can also disable `debug` in `app.py` and add a short note in the file.
