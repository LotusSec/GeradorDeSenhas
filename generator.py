import string
import secrets
from colorama import init, Fore

init(autoreset=True)

def gerar_senha(tamanho, caracteres):
    senha = ""

    for i in range(tamanho):
        letra = secrets.choice(caracteres)
        senha += letra

    return senha


def verificar_forca(senha):
    pontos = 0

    if len(senha) >= 12:
        pontos += 1

    if any(c.islower() for c in senha):
        pontos += 1

    if any(c.isupper() for c in senha):
        pontos += 1

    if any(c.isdigit() for c in senha):
        pontos += 1

    if any(c in string.punctuation for c in senha):
        pontos += 1

    if pontos <= 2:
        return "Fraca"

    elif pontos == 3:
        return "Média"

    elif pontos == 4:
        return "Forte"

    else:
        return "Muito Forte"


def main():
    tamanho = int(input("Digite o tamanho da senha: "))

    usar_maiusculas = input("Usar letras maiúsculas? (S/N): ")
    usar_minusculas = input("Usar letras minúsculas? (S/N): ")
    usar_numeros = input("Usar números? (S/N): ")
    usar_simbolos = input("Usar símbolos? (S/N): ")

    caracteres = ""

    if usar_minusculas.upper() == "S":
        caracteres += string.ascii_lowercase

    if usar_maiusculas.upper() == "S":
        caracteres += string.ascii_uppercase

    if usar_numeros.upper() == "S":
        caracteres += string.digits

    if usar_simbolos.upper() == "S":
        caracteres += string.punctuation

    if caracteres == "":
        print(Fore.RED + "Erro: Você precisa escolher pelo menos um tipo de caractere!")
        return

    senha = gerar_senha(tamanho, caracteres)
    forca = verificar_forca(senha)

    if forca == "Fraca":
        barra = "██░░░░░░░░"

    elif forca == "Média":
        barra = "█████░░░░░"

    elif forca == "Forte":
        barra = "████████░░"

    else:
        barra = "██████████"

print(Fore.YELLOW + "\n==============================" + Style.RESET_ALL)
print(Fore.YELLOW + "🔐 SENHA GERADA" + Style.RESET_ALL)
print(Fore.YELLOW + "==============================" + Style.RESET_ALL)
print(senha)
print()
print(f"📊 Força: {barra} {forca}")

if __name__ == "__main__":
    main()
