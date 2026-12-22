# monte o algoritimo para retornar true ou false
# se o aluno aprovado com media acima de 7
# e frequencia acima ou igual a 75
#use input para informar a medida e a frequencia 
#monte o print para o retorno das iformações




media = float(input("Informe a média do aluno: "))
frequencia = float(input("Informe a frequência do aluno (em %): "))


aprovado = (media >= 7) and (frequencia >= 75)


print(f"Média: {media}")
print(f"Frequência: {frequencia}%")
print(f"Aluno aprovado? {aprovado}")
