def eje1():
    n1 =int (input("ingresar un numero: "))
    n2 = int (input("ingresar otro numero: "))
    r = n1 + n2
    print("el resultado: ", r)
   
##eje1()


def eje2():
    n1 = int (input("ingrese su primer numero: "))
    n2 = int (input("ingrese su segundo numero: "))
    n3 = int (input("ingrese su tercer numero: "))
    n4 = int (input("ingrese su cuarto numero: "))
    resultado = n1 + n2 + n3 + n4
    print("el resultado es: ", resultado)
##eje2()


def eje3():
    lado1 = int (input("ingrese un numero: "))
    lado2 = int (input("ingrese otro numero: "))
    if(lado1==lado2):
        print("no es un rectangulo")
    else:
        superficie= lado1*lado2
        print("la superficie es de: ", superficie)
##eje3()


def eje4():
    cara1 = float(input("ingrese el secimal: "))
    superficie = cara1*cara1
    print("la cara del cuadrado es de: ", superficie)
##eje4()


def eje5():
    hora = float(input("ingrese una hora: "))
    minutos = float(input("ingrese los minutos: "))
    segundo = float(input("ingrese los segundos: "))
   
    h = hora*3600
    m = minutos*60
    resultado = h=m=segundo
    print("el valor en segundo es: ", resultado)
##eje5()


def eje6():
    altura = float(input("ingrese un valor: "))
    largo = float(input("ingrese un largo: "))
   
    superficie = (altura*largo)/2
    print("la superficie es de: ", superficie)
##eje6()


def eje7():
    n1 = int (input("ingrese su primer numero: "))
    n2 = int (input("ingrese su segundo numero: "))
    n3 = int (input("ingrese su tercer numero: "))
    n4 = int (input("ingrese su cuarto numero: "))
    n5 = int (input("ingrese su primer numero: "))
    n6 = int (input("ingrese su segundo numero: "))


    r = (n1 + n2 + n3 + n4 + n5 + n6)/5


    print("el promedio es de: ", r)
##eje7()


def eje8():
    n1 = int(input("ingrese un valor para un parcial: "))
    n2 = int(input("ingrese un valor para un total: "))

    r = (n1/n2)*100

    print("el porcentaje es de: ", r ,"%")
##eje8()    

def eje9():
    fecha = int(input("ingreese una fecha: "))
    año = fecha % 1000
    m = fecha % 1000000
    mes= int(m/10000)
    dia = int(fecha / 1000000)
    print("el dia es: ",dia, "el mes es de: ", mes, "el año es de: ", año)
##eje9()

def eje10():
    examen = int(input("ingrese la nota del examen: "))
    tps = int(input("ingrese la nota del tp: "))
    exi = int(input("ingrese la nota del examen integrador: "))
    r1 = examen * 0.3
    r2 = tps * 0.2
    r3 = exi * 0.5
    rf = r1 + r2 + r3
    if(rf<=5):
        print("notas regulares")
    else:
        print("las notas son: ", rf)
##eje10()

def eje11():
    av = int(input("autos vendidos: "))
    vd = int(input("valor de la venta por la unidad: "))
    c = av*200
    a = vd * 0.05
    r = c + a + 5500
    print("el salario total del empleado es de: ", r)
##eje11()