senha = input("Digite a senha: ")

while True:
    if not (len(senha) >= 12 and any(char.isupper() for char in senha) and any(char.islower() for char in senha) and any(char.isdigit() for char in senha) and any(char in "!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in senha)):
        print("nao atende aos requisitos de segurança.")
        senha = input("Digite a senha: ")
    
    else:
        print("requisitos de segurança atendidos.")
        break