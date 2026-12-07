# Job feed

A small Python job feed that cleans 325 fictional posts from `data/jobs.json`.

## Changes we made

- **Experience ranges.** The feed now checks the minimum years required, so a
  role marked `0-2 yrs` is included in the fresher feed.
- **City names and duplicates.** City aliases match regardless of case.
  Duplicate detection uses the normalized company, title, and city and keeps
  the first listing.
- **Search API.** `GET /jobs` supports city and title filters and returns
  fresher jobs as JSON, newest first.

![Before and after. A 0–2 year job now qualifies, Bangalore normalizes to Bengaluru, and two copies of the same post become one.](docs/images/feed-before-after.png)

![API output. A Pune analyst search returns one Data Analyst job at Acme Labs, and a search with no matches returns an empty array.](docs/images/jobs-api-output.png)

## Run locally

From the repository root, install the dependencies and start Flask.

```sh
python -m pip install -r requirements.txt
python -m flask --app app run
```

`GET /jobs?city=Pune&q=analyst` returns a JSON array of fresher jobs, newest first.
Both filters are optional and case-insensitive. `city` matches the normalized city
(including aliases), and `q` matches a substring of the job title. A search with no
matches returns `[]`. Python callers can include jobs at all experience levels by
passing `fresher_only=False` to `jobfeed.feed.search`.

## Run the tests

```sh
python -m pip install pytest
pytest -q
```
