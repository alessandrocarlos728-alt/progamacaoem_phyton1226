eempresa = "tech infromatica"

cod = 101
produto = "notebook"
categoria = "informatica"
preco_compra = 1800.00
preco_venda = 2500.00
quantidade = 4
custo_total = preco_compra * quantidade
receita_potencial = preco_venda * quantidade
lucro_bruto = receita_potencial - custo_total





print("="*60)
print("TECH INFORMATICA - CONTROLE DE ESTOQUE")
print("="*60)
print(f"codigo: {cod}")
print(f"produto: {produto}")
print(f"Categoria: {categoria}")
print(f"Preço de compra: R$ {preco_compra:.2f}")
print(f"Preço de venda: R$ {preco_venda:.2f}")
print(f"Quantidade: {quantidade}")
print("-" * 40)
print(f"Custo total: R$ {custo_total:.2f}")
print(f"Receita potencial: R$ {receita_potencial:.2f}")
print(f"Lucro bruto potencial: R$ {lucro_bruto:.2f}")