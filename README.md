# File Organizer

Sorts files in a folder into extension-based subfolders. Preview the planned moves before applying them.

## Features

- Dry-run by default
- Extension categories and collision-safe names
- Optional polling watch mode

## Tech stack

Python 3.10+ standard library (`pathlib`, `shutil`).

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py ./Downloads
python main.py ./Downloads --execute
```

## How it works

Files in the selected folder are grouped by lowercase suffix. Preview is the default; `--execute` performs each planned move. Existing destination names receive a numeric suffix.

## Project structure

```text
main.py
tests/
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add configurable categories and recursive mode
- Add event-driven watching with watchdog

## License (MIT)

See [LICENSE](LICENSE).
