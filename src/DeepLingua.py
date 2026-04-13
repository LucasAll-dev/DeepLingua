import argparse
import json
import time
import re
import pdfplumber
from tqdm import tqdm
from transformers import MarianMTModel, MarianTokenizer
from escritorText import escritorTexto

# =========================
#  BANNER
# =========================
def banner():
    art = """
    ██████╗ ███████╗███████╗██████╗ ██╗     ██╗███╗   ██╗ ██████╗ ██╗   ██╗ █████╗ 
    ██╔══██╗██╔════╝██╔════╝██╔══██╗██║     ██║████╗  ██║██╔════╝ ██║   ██║██╔══██╗
    ██║  ██║█████╗  █████╗  ██║  ██║██║     ██║██╔██╗ ██║██║  ███╗██║   ██║███████║
    ██║  ██║██╔══╝  ██╔══╝  ██║  ██║██║     ██║██║╚██╗██║██║   ██║██║   ██║██╔══██║
    ██████╔╝███████╗███████╗██████╔╝███████╗██║██║ ╚████║╚██████╔╝╚██████╔╝██║  ██║
    ╚═════╝ ╚══════╝╚══════╝╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝
    """
    print("\033[92m" + art + "\033[0m")
    time.sleep(0.2)
    print("\033[94m DeepLingua - Offline Neural Translator\033[0m")
    print("\033[90m Powered by MarianMT / NLP Transformers\033[0m")
    print("\033[90m---------------------------------------------\033[0m\n")


# =========================
#  MODELO IA
# =========================
MODEL_NAME = "Helsinki-NLP/opus-mt-tc-big-en-pt"

print("Carregando modelo...")

tokenizer = MarianTokenizer.from_pretrained(MODEL_NAME)
model = MarianMTModel.from_pretrained(MODEL_NAME)

print("Modelo carregado com sucesso\n")


# =========================
#  LIMPEZA
# =========================
def clean_text(text):
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"-\s+", "", text)
    return text.strip()


# =========================
#  CHUNK
# =========================
def chunk_text(text, size=50):
    words = text.split()
    return [" ".join(words[i:i+size]) for i in range(0, len(words), size)]


# =========================
#  PDF => DATASET
# =========================
def extract_pdf(pdf_path):
    dataset = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text()

            if not text:
                continue

            text = clean_text(text)
            chunks = chunk_text(text)

            for chunk in chunks:
                dataset.append({
                    "chunk": chunk,
                    "page": page_num + 1,
                    "source": pdf_path
                })

    return dataset


# =========================
#  SALVAR JSON
# =========================
def save_dataset(data, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# =========================
#  TRADUÇÃO
# =========================
def translate_text(text):
    tokens = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    output = model.generate(**tokens)
    return tokenizer.decode(output[0], skip_special_tokens=True)


# =========================
#  PROCESSAR DATASET
# =========================
def process_dataset(data, output_path):
    print("\nTraduzindo dataset...\n")

    for item in tqdm(data, desc="DeepLingua translating", ncols=80):
        chunk = item.get("chunk", "")

        if not chunk:
            continue

        translated = translate_text(chunk)
        escritorTexto([translated], output_path)
        #print("\n Original:", chunk)
        #print(" Traduzido:", translated)


# =========================
#  MAIN
# =========================
def main():
    parser = argparse.ArgumentParser(
        description="DeepLingua - Offline Neural Translator"
    )

    parser.add_argument("-p", "--pdf", help="PDF input") # se o usuário fornecer um PDF, extraímos o texto e criamos um dataset JSON - argumento opcional
    parser.add_argument("-d", "--dataset", required=True, help="JSON output") # se o usuário já tiver um dataset JSON, carregamos ele diretamente - argumento obrigatório
    parser.add_argument("-o", "--output", help="escreve a traducao em (TXT)") # caminho para salvar o texto traduzido - argumento opcional

    args = parser.parse_args()

    banner()

    # PDF => dataset
    # se o usuário fornecer um PDF, extraímos o texto e criamos um dataset JSON
    if args.pdf:
        data = extract_pdf(args.pdf)
        save_dataset(data, args.dataset)
    else: # se o usuário já tiver um dataset JSON, carregamos ele diretamente
        with open(args.dataset, "r", encoding="utf-8") as f:
            data = json.load(f)


    print(f"Dataset salvo em: {args.dataset}")
    print(f"Total chunks: {len(data)}")

    # tradução
    process_dataset(data, args.output)


if __name__ == "__main__":
    main()