

# desenvolova o orçamento 
largura = 10
comprimento = 25
preco_m2 = 180.00

# 1. Determinar a área
area = largura * comprimento

# 2. Elaborar o orçamento
valor_total = area * preco_m2

# 3. Exibir o resultado esperado
print("ORÇAMENTO DO TERRENO")
print(f"Largura: {largura} m")
print(f"Comprimento: {comprimento} m")
print(f"Área: {area} m²")
print(f"Preço por m²: R$ {preco_m2:.2f}")
print(f"Valor total: R$ {valor_total:.2f}")
