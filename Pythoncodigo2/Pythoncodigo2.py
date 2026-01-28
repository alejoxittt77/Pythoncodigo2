num = 8 

def sumatoria(num):
    arreglo_numero = [0] * num
    total = 0  

    for i in range(num):
        arreglo_numero[i] = int(input("Por favor, ingresa un nuevo numero\n"))
        total += arreglo_numero[i]

    print("Valores del arreglo\n")
    for i in range(num):
        print(f"arreglo_numero[{i}] = {arreglo_numero[i]}")

    return total


def main():
    print("Sumatoria numeros - Arreglos unidimensional (Lista: Renglon o Columna)")
    print("Ingrese 8 numeros")

    resultado = sumatoria(num)
    print("\nEl resultado de la suma es:", resultado)


if __name__ == "__main__":
    main()

    