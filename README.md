# Sequence Alignment Tool

## Features
- Needleman-Wunsch Global Alignment
- Smith-Waterman Local Alignment
- Visual scoring matrix
- Final alignment display

## Run
pip install -r requirements.txt
python app.py

## Deploy on Render
1. Push this repository to GitHub.
2. Create a new Web Service on Render.
3. Set Environment to `Python`.
4. Use the following build and start commands:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Render will expose the app on the configured URL.
