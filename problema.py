
if __name__=="__main__":
    calif=1
    promedio=0
    contador=0
    while calif>=0:
        print("Ingrese la calificación: ")
        calif_caracter=input()
        calif=int(calif_caracter)
        if calif<0:
            exit()
        promedio+=calif
        contador+=1
    
    if(contador!=0):
        promedio=promedio/contador
    print("El promedio de calificaciones es: ", promedio)
    print("El número de estudiantes es: ", contador)
        