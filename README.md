# blackjack

- **Name:** [Your Name]
- **Registration Number:** [Your Registration Number]

A two-player terminal Blackjack game written in Python. Both players are dealt two cards from a shuffled 4-deck shoe and take turns choosing whether to hit or stand until someone busts or both players compare totals. Includes a plain terminal-style browser demo powered by Pyodide (Python compiled to WebAssembly) for GitHub Pages.

## Features

- Two-player card game using standard Blackjack values (number cards = face value, J/Q/K = 10, Ace = 1)
- 4-deck shoe generated with Python's `random` module
- Turn-by-turn hit/stand loop with bust and tie detection
- ASCII winner banner printed at the end of each round
- Zero third-party Python dependencies

## Project Structure

```text
blackjack/
├── final_blackjack.py   # Main Python game script
├── index.html           # Plain terminal browser demo via Pyodide (WebAssembly)
└── README.md
```

## Running Locally

Requires Python 3.

```bash
python final_blackjack.py
```

## Running the Live Browser Demo (GitHub Pages)

`index.html` loads `final_blackjack.py` directly inside **Pyodide** (CPython compiled to WebAssembly) and renders it in a plain, full-screen browser terminal.

- **Test locally:**
  ```bash
  python -m http.server 8000
  ```
  Then open `http://localhost:8000`.
- **Deploy on GitHub Pages:**
  Push this folder as a GitHub repo -> **Settings -> Pages -> Deploy from a branch** -> select `main` and `/ (root)`.
