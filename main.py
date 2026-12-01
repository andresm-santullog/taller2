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
    pass


#funciones de la actividad C

if __name__ == "__main__":
    imagen = plt.imread("data/cria-leopardo-nieves.png")
    # Conservamos RGB (sin transparencia) y convertimos de 0-1 a 0-255.
    imagen = np.round(imagen[:, :, :3] * 255).astype(np.uint8)

    colores = color_frecuente(imagen)
    print("Color más frecuente:", colores[0])

    imagen_azul = blue_invasion(imagen, colores)
    plt.imshow(imagen_azul)
    plt.axis("off")
    plt.show()
