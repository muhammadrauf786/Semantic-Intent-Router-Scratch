# Contributing

Thanks for your interest in the Semantic Intent Router.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for behaviour changes such as stopword removal, TF-IDF weighting, or score reporting.
- Routing fixes need a failing query added as a test first, with the expected route or None.
- Keep runtime dependencies at zero unless there is a strong reason.
- One focused change per pull request, with test output in the description.
