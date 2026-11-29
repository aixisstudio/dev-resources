# Contributing

Contributions are welcome when they improve the usefulness of the map rather than increasing link count.

## Inclusion standard

A resource should be:

- Legal to access at the link provided.
- Specific enough that a learner knows what to do next.
- Free, meaningfully free, or clearly labeled when only parts are free.
- Current or intentionally canonical.
- Described with an honest note about what it is best for.

## What not to add

- Pirated books or course mirrors.
- Link farms with no explanation.
- Affiliate links.
- Resources that are only free trials unless the limitation is explicit.
- Duplicate entries that do not add a distinct learning path or use case.

## Format

When adding a major resource:

1. Add it to the most relevant goal-oriented table in `README.md` or a file in `paths/`.
2. Add structured metadata to `resources.json`.
3. Run `python3 scripts/validate_resources.py`.
4. Explain in the pull request who the resource is best for.

## Tone

Be direct. A sentence such as "excellent reference, but too dense as a first course" is more useful than generic praise.
