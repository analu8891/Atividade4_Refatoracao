def real_para_dolar(valor, cotacao):
    return valor / cotacao


def dolar_para_real(valor, cotacao):
    return valor * cotacao


def main():
    print("Programa de conversão de moedas (Real ↔ Dólar).")
    cotacao = float(input("Digite a cotação atual do dólar: "))

    print("\n1 - Converter de Real para Dólar")
    print("2 - Converter de Dólar para Real")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        valor = float(input("Digite o valor em Reais: "))
        convertido = real_para_dolar(valor, cotacao)
        print(f"R${valor:.2f} equivalem a ${convertido:.2f}")
    elif opcao == 2:
        valor = float(input("Digite o valor em Dólares: "))
        convertido = dolar_para_real(valor, cotacao)
        print(f"${valor:.2f} equivalem a R${convertido:.2f}")
    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()
