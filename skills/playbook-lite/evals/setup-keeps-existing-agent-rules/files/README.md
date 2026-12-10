# shipcalc

Shipping cost calculator used by the order service. Pure Python, standard library only.

## Use

```python
from shipcalc.rates import shipping_cost
shipping_cost(subtotal=32.00, zone="B", weight_kg=1.5)
```

Command line:

```text
python -m shipcalc 32.00 B 1.5
```

## Develop

```text
python -m unittest discover -s tests -v
```

There is no build step and no linter configured.

## Release

Releases are cut by the release team: they tag `vX.Y.Z` and the internal CI publishes the package. Developers do not publish.

## Docs

- `docs/architecture.md` - how the pieces fit
- `docs/runbook.md` - procedures and things that have gone wrong
- `CHANGELOG.md`
