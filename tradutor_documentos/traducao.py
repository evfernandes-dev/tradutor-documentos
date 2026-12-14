import re

from deep_translator import GoogleTranslator


FIM_FRASE = re.compile(r'[.!?…]["”’»)]?(?=\s)|\n')
ESPACO = re.compile(r"\s+")


def dividir_texto(texto, tamanho=3000):
    """Prefere frases completas e só quebra palavras maiores que o limite."""
    if tamanho < 1:
        raise ValueError("O tamanho deve ser positivo.")

    partes = []
    inicio = 0
    while inicio + tamanho < len(texto):
        limite = inicio + tamanho
        # Olha um caractere além do limite para reconhecer uma frase no fim.
        frases = FIM_FRASE.finditer(texto, inicio, limite + 1)
        fim = max((m.end() for m in frases if m.end() <= limite), default=0)
        if not fim:
            espacos = ESPACO.finditer(texto, inicio, limite + 1)
            fim = max((min(m.end(), limite) for m in espacos), default=limite)
        partes.append(texto[inicio:fim])
        inicio = fim

    if inicio < len(texto):
        partes.append(texto[inicio:])
    return partes


def traduzir_texto(texto, idioma_origem, idioma_destino):
    tradutor = GoogleTranslator(source=idioma_origem, target=idioma_destino)
    resultado = []
    for parte in dividir_texto(texto):
        conteudo = parte.strip()
        if any(c.isalnum() for c in conteudo):
            traducao = tradutor.translate(conteudo)
            parte = parte.replace(conteudo, traducao, 1)
        resultado.append(parte)
    return "".join(resultado)
