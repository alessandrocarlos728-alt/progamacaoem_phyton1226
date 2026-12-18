funcionario = input("funcionario: ")
salariobase = float(input("salario-base: "))
taxa_gratificacao = float(input("gratificação(%): "))
taxa_desconto = float(input("Desconto sobre o salário-base (%): "))

gratificacao = salariobase * taxa_gratificacao /100
taxa_gratificacao /100
desconto = salariobase *taxa_desconto /100
salario_final = salariobase + gratificacao - desconto

print("=" * 40)
print("FOLHA DE PAGAMENTO SIMPLIFICADA")
print("=" * 40)

print(f"Funcionário: {funcionario}")
print(f"Salário-base: R$ {salariobase:.2f}")
print(f"Gratificação: R$ {gratificacao:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Salário final: R$ {salario_final:.2f}")
