numero_cero = [0]*8
valores_binarios = [1, 2, 4, 8, 16, 32, 64, 128]

start = True
while start: 

    numero_usuario = input("ingrese un numero del 0 al 255: ")

    if (int(numero_usuario) > 255) or (int(numero_usuario)) < 0:

        print("\nNumero fuera de rango\n")
    
    else:
        #Conversion

        start = False