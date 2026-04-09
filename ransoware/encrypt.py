import os

pasta = "ransomware/test_files"

print("Iniciando simulação de criptografia...\n")

for arquivo in os.listdir(pasta):
    caminho = os.path.join(pasta, arquivo)

    if os.path.isfile(caminho):
        novo_nome = caminho + ".locked"
        os.rename(caminho, novo_nome)
        print(f"[OK] {arquivo} → {arquivo}.locked")

# Criar nota de resgate
with open("ransomware/ransom_note.txt", "w") as f:
    f.write("Seus arquivos foram 'criptografados' (simulação).\n")
    f.write("Para recuperar, execute o script de descriptografia.\n")

print("\nSimulação concluída!")