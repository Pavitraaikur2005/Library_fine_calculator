# University Library Fine Calculator (Mockup + Python Backend)

This project includes a modern UI mockup and a simple Python (Flask) backend API to calculate library fines.

Files added:

- `index1.html` — UI mockup (already present)
- `app.py` — Flask server with `/api/calculate`
- `requirements.txt` — Python dependencies

Quick start (Windows PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/ in your browser. The UI will POST to `/api/calculate` and update the receipt with the server result.

Notes:

- Default rate is ₹10/day in `app.py`.
- This is a demo backend; adapt validation and persistence as needed for production.
