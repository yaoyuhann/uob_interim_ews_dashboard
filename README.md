# Moody's EWS Dashboard

A Python-based Early Warning System (EWS) dashboard built with Dash by Plotly.

## Overview

This dashboard provides risk monitoring and early warning signals for portfolio management, featuring:

- **Portfolio View**: Aggregated risk metrics and early warning signals across your entire portfolio
- **Company View**: Individual company risk profiles and detailed analysis

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation


Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Dashboard

Start the development server:

```bash
python main.py
```

The dashboard will be available at: **http://127.0.0.1:8050**

## Project Structure

```
├── main.py              # Main Dash application
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Development

The dashboard runs in debug mode by default, which enables:
- Hot reloading on code changes
- Detailed error messages
- Debug toolbar

For production deployment, set `debug=False` in `main.py`.
