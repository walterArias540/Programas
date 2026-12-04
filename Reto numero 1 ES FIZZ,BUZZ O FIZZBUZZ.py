#Programa que muestra los valores del 1 al 100 y que multiplos de 3 diga"fizz",multiplos de 5 diga"buzz" y si es multiplos de ambos diga "fizzbuzz" 
for i in range(1, 101)   :# el ciclo for repetira los numeros del 1 al 100 (101 no se cuenta por si ponemos 100 el conteo solo llega a 99)
    
    if i % 3 == 0 and i % 5 == 0:# Evaluamos primero si es múltiplo de 3 y de 5 a la vez para evitar que entre antes en los casos individuales
        print("fizzbuzz")
    elif i % 3 == 0:    # Si solo es múltiplo de 3, imprimimos "fizz"
        print("fizz")
    elif i % 5 == 0:    # Si solo es múltiplo de 5, imprimimos "buzz"
        print("buzz")
    else:
        print(i) # En cualquier otro caso, mostramos el número tal cual (con salto de línea automático)