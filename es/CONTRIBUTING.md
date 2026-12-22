# Contribuir

¡Gracias por tu interés! Puedes ayudar de muchas maneras, y las pequeñas también cuentan.

- **¿Algo está mal o es difícil de entender?** [Abre un issue](https://github.com/jlopezestrada/sklearn-basics/issues/new). Di qué notebook es y qué te confundió. Puedes escribir en español o en inglés.
- **¿Quieres corregir algo?** Abre una pull request.
- **¿Tienes una idea para un ejemplo nuevo?** Abre antes un issue, para que podamos hablarlo antes de que lo escribas.

## Prepara tu ordenador

Necesitas Python 3.12 o posterior. Haz tu propia copia del repositorio con el botón **Fork**, y después:

```bash
git clone https://github.com/YOUR-USER/sklearn-basics.git
cd sklearn-basics
pip install -r requirements-dev.txt
jupyter lab
```

## Cómo se organiza cada notebook

[Regresión lineal con datos sintéticos](supervised_learning/01_linear_regression_basic_example.ipynb) es el modelo para los notebooks nuevos:

1. La idea en unas pocas frases, y lo que vas a ver
2. Los datos
3. El modelo
4. El resultado, en una imagen principal
5. Si es bueno
6. Qué pasa cuando cambias el ajuste principal
7. Tres ejercicios para hacer por tu cuenta

Unas reglas hacen que los notebooks se parezcan:

- **Lenguaje sencillo y frases cortas.** Muchas personas empiezan aquí.
- **Una idea en cada notebook.** Si necesitas una segunda idea, escribe un segundo notebook.
- **Primero las imágenes.** Usa el estilo compartido, `plt.style.use("../style.mplstyle")`. No uses solo el color para distinguir los grupos.
- **Siempre el mismo resultado.** Da un `random_state` a todo lo que sea aleatorio.
- **Datos que todo el mundo pueda conseguir.** Usa los conjuntos de datos de scikit-learn, crea los datos, o añade un archivo pequeño a [`data/`](../data/README.md) con su fuente y su licencia.
- **El texto y los resultados coinciden.** Si el texto dice un número, se puede encontrar en un resultado o en un gráfico.

## Añadir un ejemplo

Escribe primero la versión en inglés:

- [ ] El notebook, en la carpeta de su categoría, guardado con sus resultados
- [ ] Sus respuestas en `solutions/`, en un notebook con el mismo nombre
- [ ] Su gráfico principal en `images/`
- [ ] Una fila en la galería y una línea en la lista de categorías del [README](../README.md)
- [ ] Una línea en el README de su categoría, y su sitio en la [ruta de aprendizaje](../LEARNING_PATH.md)
- [ ] Si es un modelo nuevo, un sitio para él en [Which model should I use?](../WHICH_MODEL.md)

## La versión en español

La carpeta `es/` tiene los mismos archivos, con los mismos nombres. En los notebooks, el código es igual: solo cambian los textos y los comentarios. Si no hablas inglés, abre un issue y cuéntanos el cambio en español. Este programa dice qué falta y qué se ha quedado antiguo:

```bash
python es/check.py
```

Cuando hayas traducido un archivo, apúntalo así:

```bash
python es/check.py --done supervised_learning/01_linear_regression_basic_example.ipynb
```

## Antes de abrir una pull request

Comprueba el código, y ejecuta tu notebook de principio a fin:

```bash
ruff check .
ruff format .
jupyter nbconvert --to notebook --execute --inplace path/to/notebook.ipynb
```

El workflow **Notebooks** ejecuta todos los notebooks en inglés con Python 3.12 y 3.14, y comprueba que los que están en español tienen el mismo código. No empieza solo, para ahorrar minutos de GitHub Actions. Lo inicia la persona dueña del repositorio, en la pestaña **Actions**, con **Run workflow**.

## La página web

La carpeta `website/` convierte los notebooks, los README y la galería en [la página web](https://jlopezestrada.github.io/sklearn-basics/es/), en los dos idiomas. Muestra los gráficos guardados en los notebooks, así que no los ejecuta. Para verla en tu ordenador, con Python 3.13 o posterior:

```bash
pip install -r website/requirements.txt
python website/build.py
```

Después abre `website/_build/html/es/index.html`. La versión en inglés está en `website/_build/html/index.html`. El programa se para si un ejemplo no tiene fila en la galería o no tiene soluciones, o si un enlace entre dos páginas está roto.

La página de los deslizadores no puede entrenar modelos. Por eso `python website/sliders.py` los entrena antes y guarda los resultados en `website/_static/sliders-data.js`. Ejecútalo otra vez solo si cambias un deslizador. Los textos de los deslizadores están en `website/_static/sliders-text.js`.

La página web solo cambia cuando la persona dueña del repositorio inicia el workflow **Website** en la pestaña **Actions**.
