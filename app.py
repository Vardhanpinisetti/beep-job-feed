from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
jobs = load(Path(__file__).resolve().parent / "data" / "jobs.json")


@app.get("/jobs")
def list_jobs():
    matches = search(
        jobs, city=request.args.get("city"), role_contains=request.args.get("q")
    )
    return jsonify(matches)
