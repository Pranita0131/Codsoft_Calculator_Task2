# CODSOFT – Task 2: Calculator (Python)

A modern, user-friendly calculator app built in Python with Streamlit. It supports core arithmetic operations with a polished dark theme and responsive layout.

## Features
- Clean, modern UI with gradient accents and balanced dark palette.
- Operations: Add, Subtract, Multiply, Divide, Floor Divide, Modulus, Power.
- Friendly error handling (e.g., divide by zero).
- Calculation history (session-based).
- Unit tests for reliability.

## Quickstart
1. Create a fresh virtual environment (recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
4. The browser will open automatically. If not, visit the printed local URL.

## Run tests
```bash
pytest -q
```

## Project structure
```
CODsoft/
├─ app.py                # Streamlit UI
├─ calculator.py         # Core arithmetic logic
├─ tests/
│  └─ test_calculator.py # PyTest unit tests
├─ requirements.txt
├─ README.md
└─ .streamlit/
   └─ config.toml        # Theme
```

## Notes for submission
- Keep all CODSOFT tasks in a single GitHub repo named `CODSOFT` as per instructions.
- This folder already satisfies Task 2 (Calculator). Add other tasks alongside when ready.

## Color palette
- Primary: Teal `#00BFA6`
- Background: Deep navy `#0B1220`
- Surface: Slate `#111827`
- Text: Soft gray `#E5E7EB`

Enjoy building! 🎉
