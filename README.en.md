# cache-key-simulator

[한국어](README.md)

Show how selected request fields produce a deterministic cache key.

A small, dependency-free Python command-line tool that does one job well:
**simulate cache keys**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/cache-key-simulator.git
cd cache-key-simulator
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
cache-key-simulator 'https://example.com/items?a=1' --method GET --header accept-language=ko
~~~

Run cache-key-simulator --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python cache_key_simulator.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
