# Document Translator

A simple document translation project developed in **Python**, designed for beginners.

The application lets you pick a file, choose the source and target languages, translate the content, and save the result. Translations are stored in a local history.

---

## Supported file formats

- TXT
- PDF
- DOCX
- ODT
- RTF
- XLSX
- CSV
- PPTX
- ODS
- ODP
- JPG
- JPEG
- PNG

---

## Project structure

```text
tradutor-documentos/
├── tradutor_documentos/
│   ├── main.py              # Application entry point
│   ├── requirements.txt     # Python dependencies
│   ├── schema.sql           # Reference SQL for the history table (SQLite)
│   ├── traducoes_salvas/    # Saved translations
│   └── README.md            # Short quick-start for the source folder
└── README.md                # This documentation
```

---

## Requirements

- Python 3 (with `tkinter` and `sqlite3`, which are included in the standard Windows installation).
- Tesseract OCR, only if you want to translate text inside images (JPG, JPEG, PNG). See [OCR support](#ocr-support-for-jpg-and-png).

---

## Setup and run

Open a terminal in the `tradutor_documentos` folder (where `main.py` lives) and run:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

If you prefer, you can run the interpreter directly without activating the environment:

```bash
.venv\Scripts\python.exe main.py
```

### If VS Code shows yellow warning lines

Press `Ctrl + Shift + P`, search for `Python: Select Interpreter`, and choose:

```text
.venv\Scripts\python.exe
```

Wait a few seconds for Pylance to refresh.

---

## OCR support for JPG and PNG

To extract and recognize text from images, Tesseract OCR must also be installed on Windows.

The application looks for the executable automatically. The expected default installation paths are:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
C:\Program Files (x86)\Tesseract-OCR\tesseract.exe
```

If Tesseract is not installed (or not in one of those paths), image translation will not work.

---

## Database

The application automatically creates a local SQLite database, `traducoes.db`, next to `main.py`. The `schema.sql` file documents the `traducoes` table used for the history.

The translation history stores:

- file name
- file extension
- source language
- target language
- original text
- translated text
- translation date

You do not need to install `sqlite3` or `tkinter` with pip; they are part of the standard Windows Python installation.

---

## Python dependencies

All required libraries are listed in `requirements.txt`:

```text
deep-translator
python-docx
pypdf
openpyxl
python-pptx
striprtf
odfpy
Pillow
pytesseract
```

---

## User interface

The application has a simple, beginner-friendly interface with:

- file selection
- source and target language selection
- translation button
- side-by-side original and translated text
- save translation button
- translation history
- a clean layout without unnecessary technical information
