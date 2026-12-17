# reading-time-estimator

Estimate reading and speaking time for articles and video scripts.

## Features
- Word count with configurable reading/speaking speeds
- Speaking time for scripts (default 150 wpm)
- Reading-level friendly summary line
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 reading_time_estimator.py script.txt --mode speak
python3 reading_time_estimator.py --help
```

## Tests

```bash
python3 -m unittest test_reading_time_estimator -v
```

## License

MIT
