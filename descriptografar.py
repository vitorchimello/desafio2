from cryptography.fernet import Fernet
import os

def carregar_chave():
    with open("chave.key", "rb") as f:
        return f.read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransomware.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

if __name__ == "__main__":
    chave = carregar_chave()
    diretorio = "." 
    arquivos = encontrar_arquivos(diretorio)
    for arquivo in arquivos:
        try:
            descriptografar_arquivo(arquivo, chave)
            print("Descriptografado:", arquivo)
        except Exception as e:
            print("Erro em", arquivo, ":", e)