largura = float(input("LARGURA EM METROS: ")) 
comprimento = float(input("comprimento em metros: "))
area = largura * comprimento
perimetro = 2 * (largura + comprimento)
preco_m2 = float(input("PREÇO POR METRO QUADRADO: "))
valor_total = area * preco_m2



print("=" * 40)
print("AVALIAÇÃO DE TERRENO")
print("=" * 40)

print(f"Largura: {largura:.2f} m")
print(f"Comprimento: {comprimento:.2f} m")
print(f"Área: {area:.2f} m²")
print(f"Perímetro: {perimetro:.2f} m")
print(f"Preço por m²: R$ {preco_m2:.2f}")
print(f"Valor total: R$ {valor_total:.2f}")