# Simulação de Malware com Python (Ransomware + Keylogger)

## Objetivo

Este projeto tem como objetivo simular, de forma **educacional e segura**, o funcionamento de dois tipos de malware amplamente conhecidos: **Ransomware** e **Keylogger**.

A proposta é compreender como essas ameaças atuam, quais vulnerabilidades exploram e como podemos nos proteger contra elas.

---

## Aviso Ético

Este projeto foi desenvolvido exclusivamente para fins educacionais, em ambiente controlado.

Nenhum código aqui deve ser utilizado para atividades maliciosas ou ilegais.

---

## Tecnologias Utilizadas

* Python
* Biblioteca cryptography (conceitual)
* pynput (conceitual)
* smtplib (conceitual)

---

## Ransomware Simulado

### Conceito

O ransomware é um tipo de malware que criptografa arquivos da vítima e exige pagamento para restaurar o acesso.

### Funcionamento (Simulado)

1. Identificação de arquivos
2. Aplicação de criptografia
3. Exibição de mensagem de resgate

### Pseudocódigo

```python
gerar_chave()
para cada arquivo na pasta:
    ler conteúdo
    criptografar conteúdo
    salvar arquivo criptografado
mostrar mensagem de resgate
```

---

## Keylogger Simulado

### Conceito

O keylogger é um software que registra tudo o que o usuário digita.

### Funcionamento (Simulado)

1. Captura de entradas do teclado
2. Armazenamento em arquivo
3. Envio dos dados

### Pseudocódigo

```python
iniciar captura de teclado
quando tecla pressionada:
    salvar em arquivo
periodicamente:
    enviar arquivo por email
```

---

## Defesa e Prevenção

### Medidas Técnicas

* Uso de antivírus atualizado
* Firewall ativo
* Sistemas atualizados
* Monitoramento de comportamento suspeito

### Boas Práticas do Usuário

* Não clicar em links suspeitos
* Evitar downloads desconhecidos
* Verificar remetentes de e-mail
* Usar autenticação em dois fatores

### Técnicas Avançadas

* Sandboxing
* Análise comportamental
* EDR (Endpoint Detection and Response)

---

## Evidências

As imagens deste projeto estão disponíveis na pasta `/images`, demonstrando:

* Execução da simulação de ransomware
* Arquivos de teste
* Simulação de logs de teclado
* Estrutura do projeto

---

## Como Executar (Simulação)

```bash
python ransomware_simulation.py
python keylogger_simulation.py
```

---

## Estrutura do Projeto

```
malware-simulation-python/
│
├── README.md
├── ransomware/
├── keylogger/
└── images/
```

---

## Conclusão

Este projeto permitiu compreender na prática como funcionam ameaças reais e reforçou a importância de medidas de segurança da informação.

A experiência contribuiu para o desenvolvimento de uma visão mais crítica sobre riscos digitais e proteção de dados.

---
