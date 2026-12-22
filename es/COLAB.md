# Ejecutar los notebooks en Google Colab

[Google Colab](https://colab.research.google.com) ejecuta notebooks en el navegador, así que no necesitas instalar Python. Es gratis, y solo necesitas una cuenta de Google.

## 1. Abre un notebook

1. Ve a [colab.research.google.com](https://colab.research.google.com) e inicia sesión.
2. Elige **Archivo**, después **Abrir cuaderno**, y después la pestaña **GitHub**.
3. Escribe `jlopezestrada/sklearn-basics` y pulsa Intro.
4. Elige un notebook de la lista. Los que están en español empiezan por `es/`.

También hay un camino más corto. Abre el notebook en GitHub y cambia el principio de su dirección:

| | Dirección |
| --- | --- |
| En GitHub | `https://github.com/jlopezestrada/sklearn-basics/blob/main/...` |
| En Colab | `https://colab.research.google.com/github/jlopezestrada/sklearn-basics/blob/main/...` |

## 2. Prepáralo

Colab abre solo el notebook, sin los demás archivos de este repositorio, y su versión de scikit-learn puede ser más antigua que la nuestra. Pulsa **+ Código** para añadir una celda, muévela al principio del notebook, y copia esto en ella:

```text
!git clone --depth 1 https://github.com/jlopezestrada/sklearn-basics.git
%cd sklearn-basics/es/supervised_learning
%pip install -q scikit-learn==1.10.0
```

Ejecútala antes que las demás celdas. Tarda menos de un minuto, y puedes ignorar sus avisos sobre actualizar o reiniciar. La primera línea descarga el repositorio, la segunda entra en una carpeta donde el notebook puede encontrar el estilo de los gráficos, y la tercera instala nuestra versión de scikit-learn.

Esta celda sirve para los ejemplos de **todas** las categorías. Para un notebook con soluciones, escribe `%cd sklearn-basics/es/supervised_learning/solutions` en la segunda línea.

## 3. Ejecútalo

Elige **Entorno de ejecución** y después **Ejecutar todas**. A partir de ahí, cambia el código como quieras y vuelve a ejecutar cada celda con Mayús + Intro.

## Es bueno saberlo

- **Tus cambios no se guardan en este repositorio.** Para conservarlos, elige **Archivo** y después **Guardar una copia en Drive**.
- **Colab se olvida.** Si cierras la página durante un tiempo, tienes que volver a ejecutar todas las celdas, también la primera.
- **Si algo falla**, elige **Entorno de ejecución** y después **Reiniciar sesión**, y ejecuta otra vez todas las celdas, empezando por la primera. Esta vez dice que la carpeta `sklearn-basics` ya existe, y no pasa nada.
