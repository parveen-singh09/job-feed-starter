# NOTES

**What broke**
- `min_years` took the *last* number, so "0-2 yrs" → 2 and "1-3 years" → 3, pushing freshers out. Switched to `min(...)`.
- `normalize_city` looked up aliases on the raw-cased string, so "Bangalore"/"DELHI" never matched. Now keys on `.lower()`.
- `dedupe` keyed on exact-case fields, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" counted as distinct. Now keys on trimmed-lowercased tuple. (utm params already ignored since the key excludes `url`.)

**What I added**
- `search(jobs, city, role_contains, fresher_only=True)` — filters + sorts newest first.
- `jobfeed/server.py` — stdlib `http.server`, `GET /jobs?city=&q=`, JSON out. No deps.
- `index.html` — mobile-first static feed (city dropdown + search), reads `data/jobs.json`.

**Thrown away:** nothing. Kept the stdlib server instead of pulling in Flask/FastAPI.
