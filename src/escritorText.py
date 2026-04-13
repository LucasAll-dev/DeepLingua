def escritorTexto(chunks_translated, output_path):
    with open(output_path, "a", encoding="utf-8") as f:
        for chunk in chunks_translated:
            f.write(chunk + "\n")

