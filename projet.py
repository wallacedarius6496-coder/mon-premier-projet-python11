print("bonjour et bienvenue dans mon programme !")
nom=input("entrer votre nom :")
age=int(input("entrer votre age : "))
taille=float(input("entrer votre taille en metre(ex:1.75):"))
poids=float(input("entrer votre poids en kilogramme:"))
print("====resumé de vos informations====")
nom=input("nom:")
age=int(input("age" ))
taille=float(input("taille:" "m"))
poids=float(input("poids:" "kg"))
if age>=18:
    print("vous etes majeur")
else:
    print("vous etes mineur")
imc=poids/(taille**2)
print("votre imc est de :",imc)
if imc<18.5:
    print("vous etes en insuffisance pondéreale" "trop maigre" )
elif imc<25:
    print("votre poids est normal")
elif imc<30:
    print("vous etes en sur poids")
else:
    print("vous etes en obésité")
    print("merci d'avoir utilsé ce programme")

