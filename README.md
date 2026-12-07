# Job feed

A small Python job feed that cleans 325 fictional posts from `data/jobs.json`.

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
