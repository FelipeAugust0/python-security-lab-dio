import os

pasta = "ransomware/test_files"

print("Iniciando simulação de descriptografia...\n")

for arquivo in os.listdir(pasta):
    if arquivo.endswith(".locked"):
        caminho = os.path.join(pasta, arquivo)
        novo_nome = caminho.replace(".locked", "")
        os.rename(caminho, novo_nome)
        print(f"[OK] {arquivo} → restaurado")

print("\nArquivos restaurados!")