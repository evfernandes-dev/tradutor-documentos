# Document Translator

Python desktop app that translates documents and images. Choose a file, select the source and target languages, translate, and save the result. Translations are stored in a local history.

## Formats

TXT, PDF, DOCX, ODT, RTF, XLSX, CSV, PPTX, ODS, ODP, JPG and PNG.

## Stack

Python · Tkinter · SQLite · deep-translator · pytesseract

## Run

```bash
cd tradutor_documentos
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

For image translation, install Tesseract OCR. The app creates `traducoes.db` automatically.
