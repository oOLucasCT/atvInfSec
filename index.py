import hashlib 
import os
import hmac

def proteger_senha(senha, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", senha.encode(), salt, 600000
    )
        
print("=== Cadastro de usuário")
    
usuario = input("Digite seu usuário: ")
senha = input("Digite a senha: ")

while True:
        if not (len(senha) >= 12 and any(char.isupper() for char in senha) and any(char.islower() for char in senha) and any(char.isdigit() for char in senha) and any(char in "!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in senha)):
            print("nao atende aos requisitos de segurança.")
            senha = input("Digite a senha: ")
    
        else:
            print("requisitos de segurança atendidos.")
            break 

salt = os.urandom(16)
senha_protegida = proteger_senha(senha, salt)

print("senha cadastrada com sucesso")
print("Hash da senha", senha_protegida.hex())

print("\n=== sistema de login ===")

login = input("digite seu usuario: ")
senha_login = input("digite sua senha: ")

hash_login = proteger_senha(senha_login, salt)



if login == usuario and hmac.compare_digest(hash_login, senha_protegida):
    print("Acesso autorizado")
else:
    print("Acesso negado")
