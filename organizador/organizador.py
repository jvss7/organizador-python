import os
import shutil

pasta_downloads = "C:/Users/joaov/Downloads"

print("Organizando a bagunça dos downloads...")

categorias = {
    "Imagens": [".png", ".jpg", ".jpeg"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv"],
    "Documentos": [".docx", ".txt"]
}

for nome_arquivo in os.listdir(pasta_downloads):
    caminho_completo = os.path.join(pasta_downloads, nome_arquivo)

    # ignora pastas
    if not os.path.isfile(caminho_completo):
        continue

    for nome_pasta, extensoes in categorias.items():
        if nome_arquivo.lower().endswith(tuple(extensoes)):
            destino = os.path.join(pasta_downloads, nome_pasta)

            if not os.path.exists(destino):
                os.makedirs(destino)

            try:
                shutil.move(caminho_completo, os.path.join(destino, nome_arquivo))
                print(f"Movido: {nome_arquivo} → {nome_pasta}")
            except:
                print(f"Não consegui mover: {nome_arquivo}")

            break