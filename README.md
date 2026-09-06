[README.md](https://github.com/user-attachments/files/31859417/README.md)
[requirements.txt](https://github.com/user-attachments/files/31859418/requirements.txt)
# Tradutor de Documentos

Projeto simples para iniciantes, desenvolvido em Python.

## Formatos aceitos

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

## Primeiro uso no Windows

### Forma mais fácil

Dê dois cliques em:

```text
CONFIGURAR_PROJETO.bat
```

Ele irá:

1. Criar o ambiente virtual `.venv`
2. Atualizar o pip
3. Instalar todas as bibliotecas
4. Testar as importações

Depois feche e abra o VS Code novamente.

Para executar o programa, dê dois cliques em:

```text
ABRIR_TRADUTOR.bat
```

ou execute no terminal do VS Code:

```bash
.venv\Scripts\python.exe main.py
```

## Se o VS Code continuar mostrando linhas amarelas

Pressione:

```text
Ctrl + Shift + P
```

Digite:

```text
Python: Select Interpreter
```

Escolha:

```text
.venv\Scripts\python.exe
```

Depois aguarde alguns segundos para o Pylance atualizar.

## Instalação manual

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

```bash
python -m pip install --upgrade pip
```

```bash
pip install -r requirements.txt
```

```bash
python main.py
```

## OCR para JPG e PNG

Para reconhecer texto dentro de imagens, também é necessário instalar o
Tesseract OCR no Windows.

Leia:

```text
TESSERACT_WINDOWS.md
```

O caminho padrão esperado é:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

## Banco de dados

O banco:

```text
traducoes.db
```

é criado automaticamente.

O histórico salva:

- arquivo
- extensão
- idioma original
- idioma de destino
- texto original
- texto traduzido
- data da tradução

## Dependências Python

As bibliotecas estão no arquivo:

```text
requirements.txt
```

Não instale `sqlite3` nem `tkinter` pelo pip. Eles fazem parte do Python
normalmente usado no Windows.


## Interface

A interface foi mantida simples para um projeto de iniciante, com:

- seleção de arquivo
- escolha do idioma
- botão de tradução
- texto original e traduzido lado a lado
- botão para salvar
- histórico de traduções
- visual limpo e sem informações técnicas desnecessárias na tela
