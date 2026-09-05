CREATE TABLE IF NOT EXISTS traducoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_arquivo TEXT NOT NULL,
    extensao TEXT NOT NULL,
    idioma_origem TEXT NOT NULL,
    idioma_destino TEXT NOT NULL,
    texto_original TEXT NOT NULL,
    texto_traduzido TEXT NOT NULL,
    data_traducao DATETIME DEFAULT CURRENT_TIMESTAMP
);
