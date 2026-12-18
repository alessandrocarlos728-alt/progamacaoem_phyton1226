titulo = "sistema de gerenciamento de contatos"
linha = "="*40
print(F"{linha}\n{titulo}\n{linha}")
codigo = int(input("Código: "))
nome = input("Nome: ").strip()
idade = int(input("Idade: "))
telefone = input("Telefone: ").strip()
email = input("E-mail: ").strip()
cidade = input("Cidade: ").strip()
categoria = input("Categoria: ").strip()
print(f"\n{linha}\nFICHA DO CONTATO\n{linha}")

print(f"Código: {codigo}")
print(f"Nome: {nome}")
print(f"Idade: {idade}")


print(f"\n{linha}\nFICHA DO CONTATO\n{linha}")

print(f"Código: {codigo}")
print(f"Nome: {nome}")
print(f"Idade: {idade} anos")
print(f"Telefone: {telefone}")
print(f"E-mail: {email}")
print(f"Cidade: {cidade}")
print(f"Categoria: {categoria}")

print(linha)
print("Ficha exibida com sucesso!")