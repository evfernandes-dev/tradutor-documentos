# Document Translator - source folder

This folder contains the application source code. The full documentation is in the
[repository root README](../README.md).

## Files

- `main.py` — application entry point (GUI, translation and history).
- `requirements.txt` — Python dependencies.
- `schema.sql` — reference SQL for the SQLite `traducoes` table.
- `traducoes_salvas/` — folder where translated files are saved.

## Quick start

Run these commands from this folder:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

If you prefer not to activate the environment:

```bash
.venv\Scripts\python.exe main.py
```

## OCR (JPG and PNG)

To translate text inside images, Tesseract OCR must be installed on Windows. The
application looks for it automatically at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
C:\Program Files (x86)\Tesseract-OCR\tesseract.exe
```

## Database

The application creates a local SQLite database, `traducoes.db`, in this folder. It
stores the translation history (file name, extension, languages, original and
translated text, and date).
