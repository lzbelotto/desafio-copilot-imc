def calcular_imc(peso, altura):
    """Calcula o Índice de Massa Corporal (IMC)."""
    return peso / (altura ** 2)


def classificar_imc(imc):
    """Classifica o IMC de acordo com as faixas da OMS."""
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 24.9:
        return "Peso normal"
    elif 25 <= imc < 29.9:
        return "Sobrepeso"
    elif 30 <= imc < 34.9:
        return "Obesidade grau I"
    elif 35 <= imc < 39.9:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III (mórbida)"


def main():
    print("=== Calculadora de IMC ===")
    try:
        peso = float(input("Digite seu peso em kg: "))
        altura = float(input("Digite sua altura em metros: "))
    except ValueError:
        print("⚠️ Entrada inválida! Use números com ponto decimal (ex: 1.75).")
        return

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    print(f"\nSeu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}")


if __name__ == "__main__":
    main()
