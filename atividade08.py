# Atividade 08

# Peça ao usuário:
# Nome
# Ano de nascimento
# Calcule sua idade aproximada e mostre a mensagem:
# ___, você tem ___ anos.

nome = str(input("Qual seu primeiro nome? "))
ano_nasc = int(input("Em que ano você nasceu? "))
idade = int(2025 - int(ano_nasc))
print(nome, "você tem", idade, "anos.")