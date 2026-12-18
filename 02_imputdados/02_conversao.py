produto = input("PRODUTO: ").strip()
quantidade = int(input("quantidade: "))
preco = float(input("preço:").replace(".",","))

print(type(produto))
print(type(quantidade))
print(type(preco))
print("="*40)
print("cadatro produto")
print("="*40)

print(F"produto: {produto}")
print(F"quantidade: {quantidade}")
print(F"preço: R$ {preco:.2f}")

print("\ntipos de dados")
print(type(produto))
print(type(quantidade))
print(type(preco))

