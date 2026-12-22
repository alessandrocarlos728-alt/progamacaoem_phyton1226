saldo = 1500
saque = float(input("vqlor para saque: ").replace(".",","))

if saque<=saldo: 
    print(f"saque de R$: {saque:.2f}")
    print(f"realizando com sucesso!")
    print(f"saldo atual R$: {saldo-saque}")
else:
    print(f"saque de R$: {saque:.2f} não autorizado!")
    print(f"saldo atual R$: {saldo:.2f}")
