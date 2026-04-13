# 🌐 DeepLingua - Offline Neural Translator

DeepLingua é um tradutor neural offline desenvolvido em Python que utiliza modelos da biblioteca **Transformers (MarianMT)** para traduzir textos automaticamente.

Ele foi projetado para trabalhar principalmente com **arquivos PDF**, convertendo-os em um dataset estruturado e realizando a tradução de forma eficiente em partes (*chunks*).

---

## 🚀 Funcionalidades

* 📄 Extração de texto de arquivos PDF
* 🧹 Limpeza automática do texto
* ✂️ Divisão inteligente em chunks (melhora desempenho da IA)
* 🧠 Tradução offline com modelo neural (MarianMT)
* 💾 Geração de dataset em JSON
* 📝 Exportação do texto traduzido para arquivo `.txt`
* 📊 Barra de progresso com `tqdm`

---

## 🧠 Tecnologias utilizadas

* Python 3.x
* Transformers (Hugging Face)
* MarianMT (modelo de tradução)
* pdfplumber
* tqdm
* argparse
* proetry

---

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/LucasAll-dev/DeepLingua.git
cd DeepLingua
```

Crie um ambiente virtual (recomendado):

```bash
python -m venv .venv
source .venv/bin/activate  # Linux
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Ou manualmente:

```bash
pip install pdfplumber tqdm transformers sentencepiece
```

---

## ⚙️ Como usar

### 🔹 1. Traduzir diretamente de um PDF

```bash
python DeepLingua.py -p arquivo.pdf -d dataset.json -o output.txt
```

### 🔹 2. Usar um dataset já existente

```bash
python DeepLingua.py -d dataset.json -o output.txt
```

---

## 🧾 Argumentos da CLI

| Argumento         | Descrição                                    |
| ----------------- | -------------------------------------------- |
| `-p`, `--pdf`     | Caminho do arquivo PDF de entrada (opcional) |
| `-d`, `--dataset` | Caminho do dataset JSON (obrigatório)        |
| `-o`, `--output`  | Arquivo de saída com a tradução (opcional)   |

---

## 🔄 Fluxo do Programa

1. Exibe banner inicial
2. Carrega modelo de IA (MarianMT)
3. Se PDF for fornecido:

   * Extrai texto
   * Limpa conteúdo
   * Divide em chunks
   * Salva dataset JSON
4. Se dataset já existir:

   * Carrega JSON
5. Traduz cada chunk
6. Salva resultado em arquivo `.txt`

---

## 🧹 Processamento de Texto

O texto passa por algumas etapas importantes:

* Remoção de quebras de linha
* Normalização de espaços
* Correção de palavras quebradas por hífen
* Divisão em blocos menores (chunks)

---

## 🧠 Modelo de Tradução

O projeto utiliza:

```
Helsinki-NLP/opus-mt-tc-big-en-pt
```

* Tradução: Inglês → Português
* Execução local (offline após download)
* Baseado em redes neurais (NLP)

---

## ⚠️ Observações

* O modelo é carregado na inicialização → pode demorar um pouco
* PDFs muito grandes podem gerar muitos chunks
* Tradução é feita sequencialmente (pode ser otimizada no futuro)

---

## 📜 Licença

Este projeto está sob a licença MIT.
