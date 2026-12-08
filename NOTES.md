# Notes
1. Broke: `min_years` took the highest number ("0-2 yrs" became 2); city aliases and dedupe were case-sensitive.
2. Also found: dedupe ran before the fresher filter, so a senior copy could hide the fresher copy (164 jobs vs 176 now).
3. Changed: lowest number; case/space-insensitive aliases; dedupe compares normalised cities (Bangalore = Bengaluru).
4. Changed: feed keeps the newest fresher copy. Tests are unchanged and pass; function names are unchanged.
5. Track: Frontend. `build.py` writes `data/feed.json` so the filtering logic lives only in Python.
6. Threw away: non-fresher posts and repeat company + title + city posts (325 in, 176 out). Did not build the backend track.
7. Limit: 17 "Senior" titles stay in because their experience field says they accept 0-1 years; I did not guess from titles.
8. Limit: two real openings with the same company, title and city would be merged into one.
9. Limit: `data/feed.json` must be rebuilt (`python3 build.py`) when jobs change; job links are fictional.
