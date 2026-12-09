# Pull Shark: how the tiers actually behave

Notes from tracking my own Pull Shark progress since October 2026.

## Tiers

| Tier | Merged PRs |
| --- | --- |
| x1 | 2 |
| x2 (Bronze) | 16 |
| x3 (Silver) | 128 |
| x4 (Gold) | 1024 |

## What I learned

- **Display lag is real.** I crossed 16 merged PRs on 2026-11-04 and the
  Bronze tier only appeared on my profile on 2026-11-09. A verified merged
  PR counts as earned even while the badge still shows the old tier;
  re-check the display on the next run instead of merging more to probe it.
- **GitHub counts more than the public search shows.** The public API
  search found 16 merged PRs at the Bronze crossing, but GitHub's own
  milestone named my 16th PR and the checker calibrated the internal
  total at 31: private-repository PRs count too, they are just invisible
  to the public search.
- **Self-merged PRs in my own repos count.** The milestone GitHub names
  for the 16th PR is a self-merged PR in my own template repo.
- **The checker is a mirror, not the source.** gh-achievements counts
  public data and calibrates against the milestones GitHub names. When
  the two disagree, GitHub's own achievement dialog wins.

## Working rule

Real changes only. If a day has fewer genuine changes than the target,
the honest number ships and the shortfall is stated, never padded.
