
def intercambiar_array(arreglo:list, i:int,j:int) ->None:
    temp = arreglo [i]
    arreglo[i] = arreglo[j]
    arreglo[j] = temp

def ordenar_array(arreglo: list, desc=False) -> bool:
    if type(arreglo) == list:
        retorno = True
        for i in range(len(arreglo) - 1):
            for j in range(i + 1, len(arreglo)):
                if (not desc and arreglo[i] > arreglo[j]) or (desc and arreglo[i] < arreglo[j]):
                    intercambiar_array(arreglo,i,j)
    
    else:
        retorno = False
    
    return retorno

arreglo = [34,25,76,4,3,-5,-88,-9]
print(f"ANTES: {arreglo}")
ordenar_array(arreglo, desc=True)
print(f"DESPUES: {arreglo}")

