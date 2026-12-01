import os #necesitó esto para abrir la imagen con el visor de windows
import sys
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
    mascara = np.any(coincidencias, axis=-1) #el chatgpt insistia en usar los bucles, tardaban mas y eran mas toscos.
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
def multiplicar_matrices(matrices): #aqui me generó de nuevo los bucles, y tuve que hacer un poco de steering, in a manner of speaking.
    # Cada pareja aparece una vez: (0, 1), (0, 2), ..., (98, 99).
    with tqdm(total=3, desc="Productos de matrices", unit="etapa", file=sys.stdout) as barra:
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
#Le pedí también que generara prints que no doliesen tanto al leerlos, parecían un buratacho de texto en la terminal difícil de interpretar.
if __name__ == "__main__":
    print("\n=== ACTIVIDAD A: COLORES DE LA IMAGEN ===\n")
    #A: Color más frecuente, y mostrar imagen con mensaje secreto (!). Medimos el tiempo que tarda tb
    inicio_a = time.perf_counter()
    imagen = plt.imread("data/cria-leopardo-nieves.png")
    # Conservamos RGB (sin transparencia) y convertimos de 0-1 a 0-255.
    imagen = np.round(imagen[:, :, :3] * 255).astype(np.uint8)

    colores = color_frecuente(imagen)
    print("Color más frecuente:", colores[0])

    imagen_azul = blue_invasion(imagen, colores)
    # El visor de Windows mantiene la imagen abierta sin bloquear Python. <--- Se lo he pedido para comodidad! Si no, tienes que "matar" al leopardo para seguir corriendo el codigo
    plt.imsave("data/leopardo_azul.png", imagen_azul)
    duracion_a = time.perf_counter() - inicio_a

    print("Los 10 colores más frecuentes se han sustituido por azul.")
    print("Imagen guardada: data/leopardo_azul.png")
    print(f"Tiempo (carga, procesamiento y guardado): {duracion_a:.4f} s")
    os.startfile(os.path.abspath("data/leopardo_azul.png")) # creo que lo de os lo mencionamos en clase

    #B
    print("\n=== ACTIVIDAD B: CIERRES ACEPTABLES ===\n")
    print("np.clip: los valores menores que 95 pasan a 95; los mayores que 105, a 105.")
    print("np.rint: redondea al entero más cercano; en empates, al par.")
    print("Para obtener céntimos, multiplicamos por 100, redondeamos y dividimos por 100.")
    # recortar los cierres y guardar el nuevo CSV
    cut_file()
    print("\nCSV guardado: data/cierre_aceptable.csv (dos decimales).")


    #C
    print("\n=== ACTIVIDAD C: PRODUCTOS DE MATRICES ===\n", flush=True)
    print("100 matrices de 10 x 10; 4950 parejas distintas.\n", flush=True)
    # El enunciado no fija dimensiones: usamos 100 matrices de 10 x 10. Ya que estamos ponemos a prueba al ordenador.
    matrices = np.random.default_rng().random((100, 10, 10))
    inicio = time.perf_counter()
    productos = multiplicar_matrices(matrices)
    duracion = time.perf_counter() - inicio #lo hago para comprobar si no dura mucho tiempo en otros ordenadores. el mio va rapido al menos
    print(f"\nResultado: {len(productos)} productos en {duracion:.4f} s")
    print(
        "\nLa barra cuenta 3 etapas: preparar parejas, multiplicar y seleccionar.\n"
        "np.dot calcula todo de una vez y no comunica su progreso interno.\n"
        "Por eso la barra no avanza por cada multiplicación."
    )
    print("Prueba anterior con bucles: unos 0.024 s; también fue rápida.\n")
