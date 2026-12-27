# Semantic Intent Router: Python Intent Routing From Scratch

A small Python intent router that matches a user query against route example utterances with token frequency cosine similarity and a threshold fallback, built to teach the semantic routing architecture without external APIs.

Full write-up: https://muhammadrauf.com/semantic-intent-router-python/

## Features

- Routes defined declaratively with a name and example utterances
- Pure standard library: `re`, `math`, `collections`, `typing`
- Cosine similarity over token counts, best utterance wins per route
- Threshold gate returns `None` for out of domain or empty queries, so the caller owns the fallback
- No runtime dependencies, pytest is only for tests and unittest works too

## Installation

Requires Python 3.9 or newer. Clone the repository:

```bash
git clone https://github.com/muhammadrauf786/Semantic-Intent-Router-Scratch.git
cd Semantic-Intent-Router-Scratch
python src/router.py
```

## Usage

```python
from src.router import SemanticRouter, Route

router = SemanticRouter(threshold=0.3)
router.add_route(Route("billing", [
    "I want to cancel my subscription",
    "Where is my invoice?",
    "Update my credit card",
]))
router.add_route(Route("technical_support", [
    "The system is crashing",
    "I am getting a 500 error",
    "How do I reset my password?",
]))

print(router.route("Can I see my latest invoice?"))  # billing
print(router.route("What is the weather today?"))    # technical_support, see Limitations
```

Run commands from the repository root, because tests import `src.router`. There is no packaging metadata yet, so this is not pip installable.

## Configuration

No configuration file or environment variables. The only setting is the `threshold` argument, default `0.2`. Higher means stricter matching and more `None` fallbacks.

## Testing

```bash
python -m unittest discover -s tests -v
```

Four tests cover a sales match, a support match, out of domain fallback, empty queries, and exact cosine similarity. They do not cover the demo routes.

## Limitations

- This is token overlap, not semantic embeddings. Synonyms such as refund for billing are invisible.
- No stopword removal or TF-IDF weighting, so common words can outvote intent words. In the demo, "What is the weather today?" routes to technical_support on shared stopwords, while "My app keeps crashing on startup" returns None.
- No stemming, negation handling, spelling tolerance, or language detection.
- Utterance vectors are recomputed on every query, one global threshold serves all routes, and no confidence score is returned.
- Duplicate route names, empty utterance lists, and out of range thresholds are not validated.

Treat this as a teaching model of the route, utterance, similarity, threshold, fallback architecture. For production, keep the interface and replace token counts with a real embedding encoder.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
