# 🏦 Bank Management System

A simple bank management system built in Python, available in two forms:

- **Web app** ([`app.py`](app.py)) — a [Streamlit](https://streamlit.io/) UI backed by [`bank.py`](bank.py).
- **Command-line app** ([`main.py`](main.py)) — an interactive terminal version.

Account data is stored in [`data.json`](data.json).

## Features

- Create an account (validates age ≥ 18 and a 6-digit PIN)
- Deposit money (max ₹10,000 per transaction)
- Withdraw money (checks for sufficient balance)
- Update name / email / PIN
- View account details
- Delete an account

## Setup

```bash
pip install -r requirements.txt
```

## Run

**Web app (recommended):**

```bash
streamlit run app.py
```

**Command-line app:**

```bash
python main.py
```

## Project structure

| File               | Purpose                                          |
| ------------------ | ------------------------------------------------ |
| `app.py`           | Streamlit web interface                          |
| `bank.py`          | `Bank` class used by the web app (returns results) |
| `main.py`          | Standalone command-line version                  |
| `data.json`        | Stored account data                              |
| `requirements.txt` | Python dependencies                              |
