# 1 comando no git hub

# clonar repositorio
git vlone 

## registrar dados usario 
git config --global user.name "nome usuario"
git cofing -- user.name "emailcadastrado"

# criar no branch
get switch -c nomedabranch

## atualizar repositorio 
git add .
git commit -m "nomedaatualização"
git punsh --set-upstream origin nomedabranch
<!-- OBS: este git punsh somente na primeira vez -->
<!-- depois use só? git punsh -->

## sair da branch
git switvh main

## juntar a branch à raiz do repositorio(MAIN)
<!--faça isto na main -->
git merge nomedabranch
git push origin main

## verificando credenciais no widows
no iniciar do widows digite "credenciais"
clique em "gerenciador de credenciais"