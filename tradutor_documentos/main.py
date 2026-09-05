import csv
import shutil
import sqlite3
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import pytesseract
from PIL import Image
from deep_translator import GoogleTranslator
from docx import Document
from openpyxl import load_workbook
from odf import text as odf_text, teletype
from odf.opendocument import load as load_odf
from pptx import Presentation
from pypdf import PdfReader
from striprtf.striprtf import rtf_to_text


# =========================================================
# CONFIGURAÇÕES DO PROJETO
# =========================================================

PASTA_PROJETO = Path(__file__).resolve().parent
BANCO_DADOS = PASTA_PROJETO / "traducoes.db"
PASTA_TRADUCOES = PASTA_PROJETO / "traducoes_salvas"

PASTA_TRADUCOES.mkdir(exist_ok=True)

FORMATOS_SUPORTADOS = (
    ".txt",
    ".pdf",
    ".docx",
    ".odt",
    ".rtf",
    ".xlsx",
    ".csv",
    ".pptx",
    ".ods",
    ".odp",
    ".jpg",
    ".jpeg",
    ".png",
)

IDIOMAS = {
    "Detectar automaticamente": "auto",
    "Português": "pt",
    "Inglês": "en",
    "Espanhol": "es",
    "Francês": "fr",
    "Alemão": "de",
}


# =========================================================
# OCR - TESSERACT
# =========================================================

def configurar_tesseract():
    """
    Procura o Tesseract OCR automaticamente.
    Ele é usado para ler textos em imagens JPG, JPEG e PNG.
    """

    if shutil.which("tesseract"):
        return

    caminhos_comuns = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]

    for caminho in caminhos_comuns:
        if Path(caminho).exists():
            pytesseract.pytesseract.tesseract_cmd = caminho
            return


configurar_tesseract()


# =========================================================
# BANCO DE DADOS
# =========================================================

def conectar_banco():
    return sqlite3.connect(BANCO_DADOS)


def criar_banco():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS traducoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_arquivo TEXT NOT NULL,
            extensao TEXT NOT NULL,
            idioma_origem TEXT NOT NULL,
            idioma_destino TEXT NOT NULL,
            texto_original TEXT NOT NULL,
            texto_traduzido TEXT NOT NULL,
            data_traducao DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_no_banco(
    nome_arquivo,
    extensao,
    idioma_origem,
    idioma_destino,
    texto_original,
    texto_traduzido,
):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO traducoes (
            nome_arquivo,
            extensao,
            idioma_origem,
            idioma_destino,
            texto_original,
            texto_traduzido
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        nome_arquivo,
        extensao,
        idioma_origem,
        idioma_destino,
        texto_original,
        texto_traduzido,
    ))

    conexao.commit()
    conexao.close()


def buscar_historico():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            id,
            nome_arquivo,
            extensao,
            idioma_origem,
            idioma_destino,
            data_traducao
        FROM traducoes
        ORDER BY id DESC
    """)

    registros = cursor.fetchall()
    conexao.close()

    return registros


# =========================================================
# LEITURA DOS ARQUIVOS
# =========================================================

def ler_txt(caminho):
    with open(caminho, "r", encoding="utf-8", errors="ignore") as arquivo:
        return arquivo.read()


def ler_pdf(caminho):
    leitor = PdfReader(caminho)
    paginas = []

    for pagina in leitor.pages:
        texto = pagina.extract_text() or ""

        if texto.strip():
            paginas.append(texto)

    return "\n\n".join(paginas)


def ler_docx(caminho):
    documento = Document(caminho)
    linhas = []

    for paragrafo in documento.paragraphs:
        if paragrafo.text.strip():
            linhas.append(paragrafo.text)

    for tabela in documento.tables:
        for linha in tabela.rows:
            valores = [celula.text for celula in linha.cells]
            linhas.append(" | ".join(valores))

    return "\n".join(linhas)


def ler_rtf(caminho):
    with open(caminho, "r", encoding="utf-8", errors="ignore") as arquivo:
        conteudo = arquivo.read()

    return rtf_to_text(conteudo)


def ler_odf(caminho):
    documento = load_odf(caminho)
    linhas = []

    elementos = documento.getElementsByType(odf_text.P)

    for elemento in elementos:
        texto = teletype.extractText(elemento)

        if texto.strip():
            linhas.append(texto)

    return "\n".join(linhas)


def ler_xlsx(caminho):
    planilha = load_workbook(caminho, data_only=True)
    linhas = []

    for aba in planilha.worksheets:
        linhas.append(f"--- ABA: {aba.title} ---")

        for linha in aba.iter_rows(values_only=True):
            valores = []

            for valor in linha:
                if valor is not None:
                    valores.append(str(valor))

            if valores:
                linhas.append(" | ".join(valores))

    return "\n".join(linhas)


def ler_csv(caminho):
    linhas = []

    with open(
        caminho,
        "r",
        encoding="utf-8-sig",
        errors="ignore",
        newline="",
    ) as arquivo:
        leitor = csv.reader(arquivo)

        for linha in leitor:
            linhas.append(" | ".join(linha))

    return "\n".join(linhas)


def ler_pptx(caminho):
    apresentacao = Presentation(caminho)
    linhas = []

    for numero, slide in enumerate(apresentacao.slides, start=1):
        linhas.append(f"--- SLIDE {numero} ---")

        for forma in slide.shapes:
            if hasattr(forma, "text") and forma.text.strip():
                linhas.append(forma.text)

    return "\n".join(linhas)


def ler_imagem(caminho):
    imagem = Image.open(caminho)

    try:
        return pytesseract.image_to_string(imagem)
    except pytesseract.TesseractNotFoundError:
        raise RuntimeError(
            "O Tesseract OCR não foi encontrado.\n\n"
            "Veja o arquivo TESSERACT_WINDOWS.md do projeto."
        )


def ler_documento(caminho):
    extensao = Path(caminho).suffix.lower()

    if extensao == ".txt":
        return ler_txt(caminho)

    elif extensao == ".pdf":
        return ler_pdf(caminho)

    elif extensao == ".docx":
        return ler_docx(caminho)

    elif extensao == ".rtf":
        return ler_rtf(caminho)

    elif extensao in (".odt", ".ods", ".odp"):
        return ler_odf(caminho)

    elif extensao == ".xlsx":
        return ler_xlsx(caminho)

    elif extensao == ".csv":
        return ler_csv(caminho)

    elif extensao == ".pptx":
        return ler_pptx(caminho)

    elif extensao in (".jpg", ".jpeg", ".png"):
        return ler_imagem(caminho)

    raise ValueError(
        f"O formato {extensao} não é suportado."
    )


# =========================================================
# TRADUÇÃO
# =========================================================

def dividir_texto(texto, tamanho=3000):
    partes = []

    for inicio in range(0, len(texto), tamanho):
        parte = texto[inicio:inicio + tamanho]

        if parte.strip():
            partes.append(parte)

    return partes


def traduzir_texto(texto, idioma_origem, idioma_destino):
    partes = dividir_texto(texto)
    resultado = []

    for parte in partes:
        tradutor = GoogleTranslator(
            source=idioma_origem,
            target=idioma_destino,
        )

        traducao = tradutor.translate(parte)
        resultado.append(traducao)

    return "\n\n".join(resultado)


# =========================================================
# FUNÇÕES DA INTERFACE
# =========================================================

arquivo_selecionado = ""


def atualizar_status(mensagem):
    label_status.config(text=mensagem)
    janela.update_idletasks()


def escolher_arquivo():
    global arquivo_selecionado

    caminho = filedialog.askopenfilename(
        title="Escolha um arquivo",
        filetypes=[
            (
                "Arquivos suportados",
                "*.txt *.pdf *.docx *.odt *.rtf *.xlsx *.csv "
                "*.pptx *.ods *.odp *.jpg *.jpeg *.png",
            ),
            ("PDF", "*.pdf"),
            ("Word", "*.docx"),
            ("Texto", "*.txt"),
            ("Imagens", "*.jpg *.jpeg *.png"),
            ("Planilhas", "*.xlsx *.csv *.ods"),
            ("Apresentações", "*.pptx *.odp"),
            ("Outros", "*.odt *.rtf"),
        ],
    )

    if caminho:
        arquivo_selecionado = caminho

        nome = Path(caminho).name
        extensao = Path(caminho).suffix.upper()

        label_arquivo.config(
            text=f"{nome}  •  {extensao}"
        )

        atualizar_status(
            "Arquivo selecionado. Clique em Traduzir."
        )


def limpar_campos():
    caixa_original.delete("1.0", tk.END)
    caixa_traduzido.delete("1.0", tk.END)
    atualizar_status("Campos limpos.")


def traduzir_documento():
    if not arquivo_selecionado:
        messagebox.showwarning(
            "Atenção",
            "Escolha um arquivo primeiro.",
        )
        return

    extensao = Path(
        arquivo_selecionado
    ).suffix.lower()

    if extensao not in FORMATOS_SUPORTADOS:
        messagebox.showerror(
            "Formato não suportado",
            f"O formato {extensao} não está disponível.",
        )
        return

    idioma_origem = IDIOMAS[
        campo_origem.get()
    ]

    idioma_destino = IDIOMAS[
        campo_destino.get()
    ]

    try:
        botao_traduzir.config(
            state="disabled"
        )

        atualizar_status(
            "Lendo o arquivo..."
        )

        texto_original = ler_documento(
            arquivo_selecionado
        )

        if not texto_original.strip():
            messagebox.showerror(
                "Texto não encontrado",
                "Não foi possível encontrar texto no arquivo.\n\n"
                "Se for uma imagem, tente uma imagem mais nítida.\n"
                "PDF escaneado como imagem ainda não possui OCR nesta versão.",
            )

            atualizar_status(
                "Nenhum texto encontrado."
            )
            return

        caixa_original.delete(
            "1.0",
            tk.END
        )

        caixa_original.insert(
            tk.END,
            texto_original
        )

        atualizar_status(
            "Traduzindo..."
        )

        texto_traduzido = traduzir_texto(
            texto_original,
            idioma_origem,
            idioma_destino,
        )

        caixa_traduzido.delete(
            "1.0",
            tk.END
        )

        caixa_traduzido.insert(
            tk.END,
            texto_traduzido
        )

        nome_original = Path(
            arquivo_selecionado
        ).stem

        nome_saida = (
            f"{nome_original}_traduzido.txt"
        )

        caminho_saida = (
            PASTA_TRADUCOES / nome_saida
        )

        with open(
            caminho_saida,
            "w",
            encoding="utf-8",
        ) as arquivo:
            arquivo.write(
                texto_traduzido
            )

        salvar_no_banco(
            Path(arquivo_selecionado).name,
            extensao,
            idioma_origem,
            idioma_destino,
            texto_original,
            texto_traduzido,
        )

        atualizar_status(
            "Tradução concluída e salva."
        )

        messagebox.showinfo(
            "Sucesso",
            "Documento traduzido com sucesso!\n\n"
            f"Arquivo salvo em:\n{caminho_saida}",
        )

    except Exception as erro:
        atualizar_status(
            "Ocorreu um erro."
        )

        messagebox.showerror(
            "Erro",
            str(erro),
        )

    finally:
        botao_traduzir.config(
            state="normal"
        )


def salvar_como():
    texto = caixa_traduzido.get(
        "1.0",
        tk.END,
    ).strip()

    if not texto:
        messagebox.showwarning(
            "Atenção",
            "Faça uma tradução antes de salvar.",
        )
        return

    caminho = filedialog.asksaveasfilename(
        title="Salvar tradução",
        defaultextension=".txt",
        filetypes=[
            ("Arquivo de texto", "*.txt")
        ],
    )

    if caminho:
        with open(
            caminho,
            "w",
            encoding="utf-8",
        ) as arquivo:
            arquivo.write(texto)

        messagebox.showinfo(
            "Salvo",
            "Tradução salva com sucesso.",
        )


def abrir_historico():
    registros = buscar_historico()

    historico = tk.Toplevel(janela)
    historico.title(
        "Histórico de Traduções"
    )
    historico.geometry(
        "820x430"
    )
    historico.configure(
        bg="#f3f5f7"
    )

    tk.Label(
        historico,
        text="Histórico de Traduções",
        font=("Segoe UI", 16, "bold"),
        bg="#f3f5f7",
        fg="#1f2937",
    ).pack(
        anchor="w",
        padx=20,
        pady=(20, 10),
    )

    colunas = (
        "id",
        "arquivo",
        "formato",
        "origem",
        "destino",
        "data",
    )

    tabela = ttk.Treeview(
        historico,
        columns=colunas,
        show="headings",
        height=14,
    )

    nomes = {
        "id": "ID",
        "arquivo": "Arquivo",
        "formato": "Formato",
        "origem": "Origem",
        "destino": "Destino",
        "data": "Data",
    }

    for coluna in colunas:
        tabela.heading(
            coluna,
            text=nomes[coluna],
        )

    tabela.column(
        "id",
        width=45,
        anchor="center",
    )

    tabela.column(
        "arquivo",
        width=280,
    )

    tabela.column(
        "formato",
        width=80,
        anchor="center",
    )

    tabela.column(
        "origem",
        width=80,
        anchor="center",
    )

    tabela.column(
        "destino",
        width=80,
        anchor="center",
    )

    tabela.column(
        "data",
        width=160,
        anchor="center",
    )

    for registro in registros:
        tabela.insert(
            "",
            tk.END,
            values=registro,
        )

    tabela.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(0, 20),
    )


# =========================================================
# INICIANDO O PROGRAMA
# =========================================================

criar_banco()

janela = tk.Tk()
janela.title(
    "Tradutor de Documentos"
)
janela.geometry(
    "1050x760"
)
janela.minsize(
    900,
    650
)
janela.configure(
    bg="#f3f5f7"
)


estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "TCombobox",
    padding=7,
)

estilo.configure(
    "Treeview",
    rowheight=28,
    font=("Segoe UI", 10),
)

estilo.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
)


cabecalho = tk.Frame(
    janela,
    bg="#1f2937",
    height=90,
)

cabecalho.pack(
    fill="x"
)

cabecalho.pack_propagate(
    False
)

tk.Label(
    cabecalho,
    text="Tradutor de Documentos",
    font=("Segoe UI", 22, "bold"),
    bg="#1f2937",
    fg="white",
).pack(
    anchor="w",
    padx=35,
    pady=(17, 0),
)

tk.Label(
    cabecalho,
    text="Traduza seus arquivos de forma simples e rápida",
    font=("Segoe UI", 10),
    bg="#1f2937",
    fg="#c7c9cc",
).pack(
    anchor="w",
    padx=36,
)


conteudo = tk.Frame(
    janela,
    bg="#f3f5f7",
)

conteudo.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=22,
)


card_arquivo = tk.Frame(
    conteudo,
    bg="white",
    bd=0,
    relief="flat",
)

card_arquivo.pack(
    fill="x",
    pady=(0, 15),
)

tk.Label(
    card_arquivo,
    text="1. Escolha o arquivo",
    font=("Segoe UI", 12, "bold"),
    bg="white",
    fg="#1f2937",
).pack(
    anchor="w",
    padx=20,
    pady=(15, 5),
)

tk.Label(
    card_arquivo,
    text=(
        "TXT • PDF • DOCX • ODT • RTF • XLSX • CSV • PPTX • "
        "ODS • ODP • JPG • JPEG • PNG"
    ),
    font=("Segoe UI", 9),
    bg="white",
    fg="#6b7280",
).pack(
    anchor="w",
    padx=20,
)

frame_arquivo = tk.Frame(
    card_arquivo,
    bg="white",
)

frame_arquivo.pack(
    fill="x",
    padx=20,
    pady=15,
)

botao_arquivo = tk.Button(
    frame_arquivo,
    text="Selecionar arquivo",
    command=escolher_arquivo,
    font=("Segoe UI", 10, "bold"),
    bg="#e8eaed",
    fg="#1f2937",
    activebackground="#dadce0",
    relief="flat",
    padx=18,
    pady=9,
    cursor="hand2",
)

botao_arquivo.pack(
    side="left"
)

label_arquivo = tk.Label(
    frame_arquivo,
    text="Nenhum arquivo selecionado",
    font=("Segoe UI", 10),
    bg="white",
    fg="#5f6368",
)

label_arquivo.pack(
    side="left",
    padx=15,
)


card_idiomas = tk.Frame(
    conteudo,
    bg="white",
    bd=0,
    relief="flat",
)

card_idiomas.pack(
    fill="x",
    pady=(0, 15),
)

tk.Label(
    card_idiomas,
    text="2. Escolha os idiomas",
    font=("Segoe UI", 12, "bold"),
    bg="white",
    fg="#1f2937",
).pack(
    anchor="w",
    padx=20,
    pady=(15, 10),
)

frame_idiomas = tk.Frame(
    card_idiomas,
    bg="white",
)

frame_idiomas.pack(
    fill="x",
    padx=20,
    pady=(0, 15),
)

frame_origem = tk.Frame(
    frame_idiomas,
    bg="white",
)

frame_origem.pack(
    side="left",
    padx=(0, 30),
)

tk.Label(
    frame_origem,
    text="Idioma original",
    bg="white",
    fg="#5f6368",
    font=("Segoe UI", 9),
).pack(
    anchor="w"
)

campo_origem = ttk.Combobox(
    frame_origem,
    values=list(IDIOMAS.keys()),
    state="readonly",
    width=27,
)

campo_origem.set(
    "Detectar automaticamente"
)

campo_origem.pack(
    pady=(4, 0)
)

frame_destino = tk.Frame(
    frame_idiomas,
    bg="white",
)

frame_destino.pack(
    side="left"
)

tk.Label(
    frame_destino,
    text="Traduzir para",
    bg="white",
    fg="#5f6368",
    font=("Segoe UI", 9),
).pack(
    anchor="w"
)

campo_destino = ttk.Combobox(
    frame_destino,
    values=[
        "Português",
        "Inglês",
        "Espanhol",
        "Francês",
        "Alemão",
    ],
    state="readonly",
    width=27,
)

campo_destino.set(
    "Português"
)

campo_destino.pack(
    pady=(4, 0)
)

botao_traduzir = tk.Button(
    frame_idiomas,
    text="Traduzir",
    command=traduzir_documento,
    font=("Segoe UI", 10, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    padx=28,
    pady=9,
    cursor="hand2",
)

botao_traduzir.pack(
    side="right",
    pady=17,
)


frame_textos = tk.Frame(
    conteudo,
    bg="#f3f5f7",
)

frame_textos.pack(
    fill="both",
    expand=True,
)

frame_original = tk.Frame(
    frame_textos,
    bg="white",
    bd=0,
    relief="flat",
)

frame_original.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8),
)

tk.Label(
    frame_original,
    text="Texto original",
    font=("Segoe UI", 11, "bold"),
    bg="white",
    fg="#1f2937",
).pack(
    anchor="w",
    padx=15,
    pady=(12, 8),
)

caixa_original = tk.Text(
    frame_original,
    wrap="word",
    font=("Segoe UI", 10),
    bg="#ffffff",
    fg="#1f2937",
    relief="flat",
    padx=12,
    pady=10,
)

caixa_original.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=(0, 10),
)

frame_traduzido = tk.Frame(
    frame_textos,
    bg="white",
    bd=0,
    relief="flat",
)

frame_traduzido.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(8, 0),
)

tk.Label(
    frame_traduzido,
    text="Texto traduzido",
    font=("Segoe UI", 11, "bold"),
    bg="white",
    fg="#1f2937",
).pack(
    anchor="w",
    padx=15,
    pady=(12, 8),
)

caixa_traduzido = tk.Text(
    frame_traduzido,
    wrap="word",
    font=("Segoe UI", 10),
    bg="#ffffff",
    fg="#1f2937",
    relief="flat",
    padx=12,
    pady=10,
)

caixa_traduzido.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=(0, 10),
)


rodape = tk.Frame(
    conteudo,
    bg="#f3f5f7",
)

rodape.pack(
    fill="x",
    pady=(15, 0),
)

label_status = tk.Label(
    rodape,
    text="Pronto para começar.",
    font=("Segoe UI", 9),
    bg="#f3f5f7",
    fg="#6b7280",
)

label_status.pack(
    side="left"
)

botao_historico = tk.Button(
    rodape,
    text="Histórico",
    command=abrir_historico,
    font=("Segoe UI", 9),
    bg="#e8eaed",
    fg="#1f2937",
    relief="flat",
    padx=16,
    pady=7,
    cursor="hand2",
)

botao_historico.pack(
    side="right"
)

botao_salvar = tk.Button(
    rodape,
    text="Salvar como TXT",
    command=salvar_como,
    font=("Segoe UI", 9),
    bg="#e8eaed",
    fg="#1f2937",
    relief="flat",
    padx=16,
    pady=7,
    cursor="hand2",
)

botao_salvar.pack(
    side="right",
    padx=8,
)

botao_limpar = tk.Button(
    rodape,
    text="Limpar",
    command=limpar_campos,
    font=("Segoe UI", 9),
    bg="#e8eaed",
    fg="#1f2937",
    relief="flat",
    padx=16,
    pady=7,
    cursor="hand2",
)

botao_limpar.pack(
    side="right"
)

janela.mainloop()
