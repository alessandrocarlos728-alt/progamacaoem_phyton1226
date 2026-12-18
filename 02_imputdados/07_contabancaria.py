titular = input("TITULAR: ")
saldo_inicial = float(input("SALDO INICIAL: "))
deposito = float(input("DEPÓSITO: "))
saque = float(input("SAQUE:"))

saldo = saldo_inicial
saldo += deposito
saldo -= saque


print("=" * 40)
print("EXTRATO BANCÁRIO")
print("=" * 40)

print(f"Titular: {titular}")
print(f"Saldo inicial: R$ {saldo_inicial:.2f}")
print(f"Depósito: R$ {deposito:.2f}")
print(f"Saque: R$ {saque:.2f}")
print(f"Saldo final: R$ {saldo:.2f}")