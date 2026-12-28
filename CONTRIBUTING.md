# Contributing

1. **Check what is known.** Look in the [knowledge index](docs/knowledge-index.md) and [open questions](docs/reverse-engineering/open-questions.md). Add to an existing page when one covers the subject.
2. **Start with the answer.** Then give the unit, the date, the method, the numbers and the limits.
3. **Label the evidence** with the [evidence words](docs/reverse-engineering/methodology.md#evidence-words). A calculation or a simulation is never shown as a measurement.
4. **Keep old results.** If a new result replaces one, add a dated note with a link at the top of the old page. Do not delete the old numbers.
5. **Update the index.** A new page needs a line in [docs/README.md](docs/README.md). A new answer also needs a change in confirmed findings, open questions and the knowledge index.
6. **Keep private things private.** No logins, pool names, home addresses, factory firmware or raw recordings with such data. Remove location data from photos.
7. **One subject per pull request**, from `main`, with no stacked branches. Merge with a merge commit.

```sh
python3 tools/check_repo.py .
```

Code belongs in the [firmware repository](https://github.com/holdengerr/iPollo-G1-Mini-Custom-Firmware).
