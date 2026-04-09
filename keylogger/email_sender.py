print("Simulação de envio de logs por email\n")

try:
    with open("keylogger/logs.txt", "r") as f:
        conteudo = f.read()

    print("Conteúdo que seria enviado:\n")
    print(conteudo)

except FileNotFoundError:
    print("Nenhum log encontrado.")