# Agent rules for shipcalc

## House rules

- Use British spelling in documentation and comments.
- Never change values in `shipcalc/zones.py` without a linked Finance approval.
- Commit messages start with the ticket key, for example `SHIP-123: fix rounding`.
- Do not add third-party dependencies. Standard library only.

## Testing

Run `python -m unittest discover -s tests -v` before proposing any change.
