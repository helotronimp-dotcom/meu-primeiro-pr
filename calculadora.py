def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b

if __name__ == "__main__":
    print(somar(2, 3))
    print(subtrair(10, 4))
    print(multiplicar(3, 5))
    print(dividir(10, 2))
