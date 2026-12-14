# Document Translator setup notes

Follow the [run instructions](../README.md#run) from the repository root.

## Image OCR

Install Tesseract and add it to your PATH. On Windows, the app also checks
these locations automatically.

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
C:\Program Files (x86)\Tesseract-OCR\tesseract.exe
```

## Local storage

The app saves translated text in [traducoes_salvas](traducoes_salvas/).
It creates `traducoes.db` here to store file names, extensions, languages,
original text, translations and dates. See the [SQLite schema](schema.sql).
