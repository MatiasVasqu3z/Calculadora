def parser(data):
    operacion = ["+", "-", "*", "/"]
    for i in operacion:
        if i in data:
            a , b = data.split(i, 1)
            return a.strip(), b.strip(), i 

def Suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def division(a, b):
    return a / b

def multiplicacion(a, b):
    return a * b

def main():
    while True:
        try:
            data = input("Ingrese las siguientes tipos de operaciones (+, -, *, /) y 'END' para salir : ")
            if data.upper() == "END":
                break
            else:
                a, b, op = parser(data)
                a = float(a)
                b = float(b)
                if op == "+":
                    x = Suma(a, b)
                    print(x)
                elif op == "-":
                    x = resta(a, b)
                    print(x)
                elif op == "*":
                    x = multiplicacion(a, b)
                    print(x)
                elif op == "/":
                    x = division(a,b)
                    print(x)     
        except ValueError:
            print("Error: ingrese numeros no letras")
        except ZeroDivisionError:
            print("Error: indefinido")

if __name__ == "__main__":
    main()