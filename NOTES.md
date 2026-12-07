# Notes

- Experience ranges used the upper bound, dropping jobs that accept 0 or 1 years.
- City aliases and duplicate checks were case-sensitive, so equivalent posts could survive cleaning.
- The parser now takes the lowest year count. Duplicate keys use normalized city, company, and title.
- I discard later copies of the same post and keep the first copy with its original URL.
- Search and `GET /jobs` filter by city and title substring and return the fresher feed newest first.
