# iPhone-Style Calculator

A small desktop calculator built with Python and Tkinter, inspired by the classic iPhone calculator layout. The project demonstrates event-driven programming, GUI development and separation of application logic from the interface.

## Screenshot

![iPhone-style calculator showing a completed calculation](docs/screenshot.png)

## Features

- Dark, iPhone-inspired interface with mouse and keyboard support.
- Addition, subtraction, multiplication, division and modulo.
- Decimal numbers, sign toggle, clear and backspace.
- Previous expression display and error recovery.
- Arithmetic-only expression evaluation without Python's `eval()`.
- Independent calculation logic with unit tests.

The % button performs modulo (remainder), rather than the iOS percentage operation.

## Run locally

Requires Python 3.10 or newer with Tkinter installed. On Debian/Ubuntu, install `python3-tk` if Tkinter is missing.

```bash
git clone https://github.com/ataberkgunes/iphone-calculator-tkinter.git
cd iphone-calculator-tkinter
python calculator.py
```

Use `python3` instead of `python` if required by your system.

## Keyboard controls

| Key | Action |
| --- | --- |
| 0–9 | Number input |
| + - * / % | Arithmetic operators |
| . or , | Decimal point |
| Enter or = | Calculate |
| Backspace | Remove last input |
| Esc | Clear |
| < | Toggle current operand sign |

Entering a digit after a result starts a new calculation. An operator continues from the result.

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests cover arithmetic precedence, validation, decimals, sign changes, operator replacement and error recovery. GitHub Actions runs them on Windows and Linux.

## Project structure

```text
calculator.py         Tkinter interface
calculator_engine.py  Arithmetic and calculator state
tests/                Unit tests
```

## Author

Ataberk Güneş

## License

MIT — see [LICENSE](LICENSE).
