
[README.md](https://github.com/user-attachments/files/31859417/README.md)  
[requirements.txt](https://github.com/user-attachments/files/31859418/requirements.txt)

# Document Translator

A simple document translation project developed in Python, designed for beginners.

## Supported File Formats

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

## First-Time Setup on Windows

### Easiest Method

Double-click the following file:

```text
CONFIGURAR_PROJETO.bat
```

This script will automatically:

1. Create the `.venv` virtual environment
2. Upgrade pip
3. Install all required dependencies
4. Test the library imports

Once the setup is complete, close and reopen VS Code.

To launch the application, double-click:

```text
ABRIR_TRADUTOR.bat
```

Alternatively, run the following command in the VS Code terminal:

```bash
.venv\Scripts\python.exe main.py
```

## Fixing Yellow Warning Lines in VS Code

If VS Code continues displaying yellow warning lines, press:

```text
Ctrl + Shift + P
```

Search for:

```text
Python: Select Interpreter
```

Select:

```text
.venv\Scripts\python.exe
```

Wait a few seconds for Pylance to refresh.

## Manual Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
.venv\Scripts\activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## OCR Support for JPG and PNG

To extract and recognize text from images, Tesseract OCR must also be installed on Windows.

For installation instructions, see:

```text
TESSERACT_WINDOWS.md
```

The expected default installation path is:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

## Database

The application automatically creates a local SQLite database:

```text
traducoes.db
```

The translation history stores:

- File name
- File extension
- Source language
- Target language
- Original text
- Translated text
- Translation date

## Python Dependencies

All required Python libraries are listed in:

```text
requirements.txt
```

There is no need to install `sqlite3` or `tkinter` using pip, as they are typically included with standard Python installations on Windows.

## User Interface

The application features a simple and beginner-friendly interface, including:

- File selection
- Source and target language selection
- Translation button
- Side-by-side original and translated text
- Save translation button
- Translation history
- Clean and intuitive design without unnecessary technical information


