print("Simulação de Keylogger iniciada")
print("Digite algo (digite 'sair' para encerrar)\n")

with open("keylogger/logs.txt", "a") as f:
    while True:
        texto = input("> ")

        if texto.lower() == "sair":
            break

        f.write(texto + "\n")

print("\nLogs salvos em keylogger/logs.txt")