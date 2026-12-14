# Document Translator

This desktop app sends extracted text to Google Translate over the internet.
It saves translations as TXT files and keeps a local SQLite history.

Open TXT, PDF, DOCX, ODT, RTF, XLSX, CSV, PPTX, ODS or ODP files.
Install Tesseract OCR for JPEG and PNG images. PDFs need selectable text.

## Run

Use Python 3.10 or later with Tkinter. On Linux or macOS, run these commands
from the repository root. On Windows, activate the environment with
`.venv\Scripts\activate.bat` in Command Prompt.

```bash
cd tradutor_documentos
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Run `python -m unittest` in the same directory for offline text splitting tests.

[OCR setup and local storage](tradutor_documentos/README.md)
