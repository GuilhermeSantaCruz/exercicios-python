sexo = input("Informe seu sexo: [M/F] ").strip().upper()[0]
while sexo not in "MF":
    sexo = input("ERRADO! Informe seu sexo: [M/F] ").strip().upper()[0]
print(f"O sexo {sexo} foi cadastrado com sucesso. ")