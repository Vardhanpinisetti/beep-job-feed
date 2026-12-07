"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    numbers = (int(number) for number in re.findall(r"\d+", e))
    return min(numbers, default=None)

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen = set()
    unique_jobs = []
    for job in jobs:
        key = (
            job["company"].strip().casefold(),
            job["title"].strip().casefold(),
            normalize_city(job["city"]).casefold(),
        )
        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)
    return unique_jobs

def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search cleaned jobs by city and title substring, newest first."""
    city = normalize_city(city or "")
    role_contains = (role_contains or "").strip().casefold()
    candidates = (
        fresher_feed(jobs)
        if fresher_only
        else [dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)]
    )
    matches = [
        job
        for job in candidates
        if (not city or job["city"] == city)
        and role_contains in job["title"].casefold()
    ]
    return sorted(matches, key=lambda job: job.get("posted_on") or "", reverse=True)
