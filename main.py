import os #necesitó esto para abrir la imagen con el visor de windows
import time #contando el tiempo para comprobar la eficiencia de la actividad C, me pareció que se iba a petar el pc con la multiplicación de matrices

import numpy as np
import matplotlib.pyplot as plt # parece que si es png necesita esto
from tqdm import tqdm

#funciones de la actividad A

def color_frecuente(imagen):
    pixeles = imagen.reshape(-1, 3)

    colores, cantidades = np.unique(
        pixeles, axis=0, return_counts=True
    )

    orden = np.argsort(-cantidades)
    return colores[orden[:10]]


def blue_invasion(imagen, colores):
    resultado = imagen.copy()

    # Comparamos cada pixel con todos los colores RGB de la lista.
    coincidencias = np.all(imagen[:, :, np.newaxis, :] == colores, axis=-1)
    mascara = np.any(coincidencias, axis=-1)
    resultado[mascara] = (0, 0, 255)

    return resultado

#funciones de la actividad B


def cut_file():
    cierres = np.loadtxt("data/cierres.csv", skiprows=1)

    cierres = np.clip(cierres, 95.0, 105.0)
    cierres = np.rint(cierres * 100) / 100

    np.savetxt(
        "data/cierre_aceptable.csv",
        cierres,
        delimiter=",",
        header="cierre",
        comments="",
        fmt="%.2f",
    )


#funciones de la actividad C
def multiplicar_matrices(matrices):
    # Cada pareja aparece una vez: (0, 1), (0, 2), ..., (98, 99).
    with tqdm(total=3, desc="Productos de matrices", unit="etapa") as barra:
        i, j = np.triu_indices(len(matrices), k=1)
        barra.update(1)

        # Forma: (matriz izquierda, fila, matriz derecha, columna).
        todos = np.dot(matrices, matrices)
        barra.update(1)

        # Conservamos solo las parejas en las que i < j.
        resultados = todos[i, :, j, :]
        barra.update(1)

    return resultados

##################################################

if __name__ == "__main__":
    #A: Color más frecuente, y mostrar imagen con mensaje secreto (!)
    imagen = plt.imread("data/cria-leopardo-nieves.png")
    # Conservamos RGB (sin transparencia) y convertimos de 0-1 a 0-255.
    imagen = np.round(imagen[:, :, :3] * 255).astype(np.uint8)

    colores = color_frecuente(imagen)
    print("Color más frecuente:", colores[0])

    imagen_azul = blue_invasion(imagen, colores)
    # El visor de Windows mantiene la imagen abierta sin bloquear Python. <--- Se lo he pedido para comodidad! Si no, tienes que "matar" al leopardo para seguir corriendo el codigo
    plt.imsave("data/leopardo_azul.png", imagen_azul)
    os.startfile(os.path.abspath("data/leopardo_azul.png")) # creo que lo de os lo mencionamos en clase

    #B
    print("La función numpy.clip recorta los valores de una lista de numeros en tanto que si superan un valor máximo se guarden como ese valor máximo, y de la misma manera, si no superan un valor mínimo, quedan guardadas como ese valor mínimo.")
    print("La función numpy.rint redondea los valores de una lista de numeros al entero más cercano, y (esto es un caso especial mencionado en las notas mas abajo) si el valor es exactamente a la mitad, redondea al entero *par* más cercano.")
    # recortar los cierres y guardar el nuevo CSV
    cut_file()


    #C
    # El enunciado no fija dimensiones: usamos 100 matrices de 10 x 10.
    matrices = np.random.default_rng().random((100, 10, 10))
    inicio = time.perf_counter()
    productos = multiplicar_matrices(matrices)
    duracion = time.perf_counter() - inicio
    print(f"Actividad C: {len(productos)} productos en {duracion:.4f} segundos")
