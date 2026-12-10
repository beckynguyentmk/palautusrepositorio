# Project guidance

This is a small interactive Python application:

- `src/index.py` owns the top-level menu and exits on a selection other than `a`,
  `b`, or `c`.
- `src/pelifactory.py` maps menu selections to concrete game classes.
- `src/kivipaperisakset.py` contains the shared game loop and the template-method
  hooks `_ensimmaisen_siirto()` and `_toisen_siirto()`.
- `src/kps_pelaaja_vs_pelaaja.py`, `src/kps_tekoaly.py`, and
  `src/kps_parempi_tekoaly.py` provide the three game variants.
- `src/tuomari.py` scores moves and prints the match totals.
- `src/tekoaly.py` cycles through moves; `src/tekoaly_parannettu.py` stores recent
  moves and predicts the player's next move.

Game moves use the short strings `k`, `p`, and `s`. Valid moves continue the loop;
either invalid move terminates the round.

## Running and validation

This project uses Python 3.14 and `uv`. The local version is recorded in
`.python-version`.

```sh
cd viikko7/kivi-paperi-sakset
uv sync
uv run python src/index.py
```

Start the browser interface with:

```sh
cd viikko7/kivi-paperi-sakset
uv run python src/web.py
```

Then open `http://127.0.0.1:8000`.

Run the browser tests headlessly with:

```sh
cd viikko7/kivi-paperi-sakset
bash run_robot_tests.sh
```

`uv sync` is optional for this project because `pyproject.toml` declares no
dependencies. A quick non-interactive smoke test is:

```sh
cd viikko7/kivi-paperi-sakset
printf 'q\n' | uv run python src/index.py
```

There is no build or lint configuration in `kivi-paperi-sakset`. Python unittest
tests are in `tests/`, and browser tests are in `src/tests/`.

## Code conventions

- Imports are module-local and use bare module names such as `from tuomari import
  Tuomari`; preserve this style when running code from `src/index.py`.
- Keep variant-specific behavior behind `_toisen_siirto()` and, when needed, in
  the variant constructor.
- Use `pelaa()` as the public entry point for a game object created by
  `luo_peli()`.
- `KiviPaperiSakset` is the shared base class for all variants; do not duplicate
  the input loop or scoring logic in subclass implementations.
- Match the existing Finnish names and strings unless the task explicitly changes
  the public language or interface.
- Make the smallest changes necessary to complete the requested task.
- Do not introduce new dependencies, abstractions, or files unless necessary.
