
import os
import shutil

EXTENSOES = {
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "Áudio": [".mp3", ".wav", ".ogg"],
    "Vídeos": [".mp4", ".avi", ".mov"],
    "Compactados": [".zip", ".rar", ".7z"]
}

def criar_pastas(pasta_base):
    for categoria in EXTENSOES.keys():
        caminho = os.path.join(pasta_base, categoria)
        if not os.path.exists(caminho):
            os.makedirs(caminho)

def mover_arquivo(arquivo, pasta_base):
    _, extensao = os.path.splitext(arquivo)
    extensao = extensao.lower()

    for categoria, lista_ext in EXTENSOES.items():
        if extensao in lista_ext:
            destino = os.path.join(pasta_base, categoria, arquivo)
            shutil.move(os.path.join(pasta_base, arquivo), destino)
            print(f"Movido: {arquivo} → {categoria}")
            return

    outros_path = os.path.join(pasta_base, "Outros")
    if not os.path.exists(outros_path):
        os.makedirs(outros_path)
    shutil.move(os.path.join(pasta_base, arquivo), os.path.join(outros_path, arquivo))
    print(f"Movido: {arquivo} → Outros")

def organizar_pasta(pasta_base):
    criar_pastas(pasta_base)

    for arquivo in os.listdir(pasta_base):
        caminho_completo = os.path.join(pasta_base, arquivo)
        if os.path.isfile(caminho_completo):
            mover_arquivo(arquivo, pasta_base)

if __name__ == "__main__":
    pasta = input("Digite o caminho da pasta que deseja organizar: ")

    if not os.path.exists(pasta):
        print(" Caminho inválido!")
    else:
        print(" Organizando arquivos...")
        organizar_pasta(pasta)
        print(" Organização concluída!")
