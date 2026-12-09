# Contributing

This is my working lab, and changes land the same way I would want them
to land in anyone else's repo.

## The rules

- **One coherent change per pull request.** A tool, a note, a template,
  a fix. If a change needs two sentences joined by "and also", it is
  probably two PRs.
- **Real changes only.** No empty, whitespace-only, or split-up filler
  PRs. The PR count is a side effect of the work, never the reason
  for it.
- **Tools must run.** Every script under `tools/` is tested before it
  lands: the pure functions have unit tests in `tests/`, and the rest
  get a smoke run against a real file.
- **Notes state their source.** A note in `notes/` says what it is
  based on (my own record, a dated observation, a linked thread), so a
  reader can tell fact from opinion.

## Running the tests

```sh
python3 -m unittest discover -s tests
```

## Pull request descriptions

Use `templates/pull-request.md`: what changed, why, and how it was
checked.
