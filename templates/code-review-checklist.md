# Code review checklist

For reviewing a pull request in this lab. Tick what you checked; a box you
could not check gets a note, not a silent pass.

## The change

- [ ] One coherent change; the title says what it does in the imperative
- [ ] The description says why, not just what
- [ ] No unrelated edits riding along

## Correctness

- [ ] Tests exist for new behaviour and were run, not just written
- [ ] Edge cases the change claims to handle are named in a test
- [ ] Nothing is claimed in the description that the diff does not do

## Shape

- [ ] Follows the style of the file it lands in
- [ ] No new dependency without a stated reason
- [ ] Docs updated where a reader would look for this change
