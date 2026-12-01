import os

import numpy as np
import matplotlib.pyplot as plt # parece que si es png necesita esto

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
    os.startfile(os.path.abspath("data/leopardo_azul.png"))

    #B
    # recortar los cierres y guardar el nuevo CSV
    cut_file()


    #C
