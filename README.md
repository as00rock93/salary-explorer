# Salary Explorer

Tool-led static site (Astro SSG) over a refreshable salary dataset. Phase-0 scaffold
for the 90-day validation plan.

## Architecture
```
etl/build_dataset.py  ->  src/data/salaries.json  ->  Astro build  ->  dist/ (static HTML)
   (Python data moat)        (handoff artifact)         (getStaticPaths)     -> Cloudflare Pages
```
Python and Node never share a process — they meet at `src/data/salaries.json`.

## Commands
```bash
npm install        # one time
npm run data       # regenerate dataset (python3 etl/build_dataset.py)
npm run dev        # local dev at http://localhost:4321
npm run build      # runs ETL + astro build -> dist/
npm run preview    # serve the built dist/ locally
```

## Quality gates (anti scaled-content)
- Rows with sample size `n < 5` are dropped (never published).
- A page is only generated if a (role, city) has >= 2 experience bands.
- Each page shows percentile bands + sample size + last-updated + an insight.

## Swap in the real pipeline
Replace `generate_mock_rows()` in `etl/build_dataset.py` with your Polars/PySpark
job. Keep the output schema identical and the rest of the site keeps working.

## Deploy
See `../CLOUDFLARE-SETUP.md`.
