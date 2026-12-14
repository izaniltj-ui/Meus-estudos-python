# Exercício 02 — Quanto rende um dia de barbearia?
# Você informa os números e o Python faz a conta.

clientes = int(input('Quantos clientes você atendeu hoje? '))
valor = float(input('Qual o valor médio por cliente? R$ '))

total = clientes * valor

print(f'Hoje foram {clientes} clientes.')
print(f'Faturamento do dia: R$ {total:.2f}')
