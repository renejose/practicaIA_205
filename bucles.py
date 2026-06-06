usuario = 'Jose'
password = 'r3n3jos3'
intento = 0
while intento < 3 :
    user = input('ingresar usuario')
    passw = input('ingresar clave')
    if usuario == user and passw == password :
        print('bienvenido al sistema')
        break
    intento= intento + 1