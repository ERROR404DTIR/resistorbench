# Resistor Bench

Decode common resistor colour bands and SMD markings with tolerance-aware output. A small offline reference for reading component labels.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/preview.svg" alt="Resistor Bench animated workflow illustration" width="100%">

## Features

- Decodes 4-band and 5-band colour codes.
- Reads 3-digit, 4-digit and R-marked SMD codes.
- Recognizes standard multiplier and tolerance colours.
- Rejects unknown colours and malformed markings.
- Uses ohms as the canonical output unit.

## Quick start

Python 3.10+; no third-party runtime packages.

```bash
python3 main.py bands brown black red gold
python3 -m unittest discover -s tests -v
```

## Example output

```text
Value: 1,000 ohm
Tolerance: ±5%
Range: 950–1,050 ohm
```

## Notes

This is a read-only reference calculator. It does not provide wiring or circuit-building instructions; component values should be checked against the part datasheet.

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — automated regression tests
- `assets/preview.svg` — animated README illustration

## Contributing

Add regression tests for edge cases, keep the tool dependency-free, and document changes to command syntax or output fields.

## License

MIT. See [LICENSE](LICENSE).
