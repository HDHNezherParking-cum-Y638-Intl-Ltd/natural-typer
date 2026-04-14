# Autotype

Human-like typing simulator for Python.

Autotype is a small utility that simulates natural human typing by emitting keyboard events. It
implements adaptive rhythm, context-aware pauses, realistic typos and correction, occasional
long "thinking" pauses (every 1–4 sentences for 30–120 seconds), and a randomized typing speed
cap (20–30 WPM by default).

## Features

- Adaptive character delays (context-aware pauses for punctuation, spaces, uppercase)
- Realistic typos and immediate correction via backspace
- Random long pauses to simulate reading/thinking (30–120s)
- Randomized typing speed cap (20–30 WPM by default)
- Minimal dependency: `pynput`

## Requirements

- Python 3.8 or newer
- `pynput`

Install the dependency:

```bash
pip install pynput
```

## Quickstart

1. Focus the text field or editor where you want the script to type.
2. Run the example script:

```bash
python human_typer.py
```

The script prints a short countdown (`Starting in 3 seconds...`) so you have time to focus the
target window before typing begins.

## Usage (programmatic)

You can import and call the `human_typing` function directly:

```python
from human_typer import human_typing

human_typing("Hello world!", error_rate=0.05)
```

- `error_rate`: probability of making a typo (default `0.06` in the example script).

## Configuration

- To change the WPM cap or make it deterministic, edit `human_typer.py` where `wpm_target` is set:

```py
# default (randomized range)
wpm_target = random.uniform(20.0, 30.0)

# or fix a specific WPM (e.g., 24)
wpm_target = 24.0
```

- To change long-pause frequency or duration, modify these lines in `human_typer.py`:

```py
sentences_until_stop = random.randint(1, 4)   # sentences before a long pause
time.sleep(random.uniform(30.0, 120.0))       # pause duration in seconds
```

- To adjust typo behavior, change `error_rate` when calling `human_typing` or edit `get_typo`.

## Safety and Limitations

- This tool sends real keyboard events to the active window. Run it in a controlled environment
  and avoid running it while you are interacting with the machine.
- Do not use this tool to impersonate people or perform deceptive actions. Use it for testing,
  demos, or accessibility experiments only.
- On some systems, `pynput` may require additional accessibility permissions.
