# Aprendizaje no supervisado

En el aprendizaje no supervisado, los datos no tienen respuestas. Nadie le dice al modelo qué flores son de la misma especie o qué pagos son raros. El modelo busca la estructura por sí mismo, y nosotros tenemos que decidir si lo que encuentra es útil.

![Cuatro centros salen de una esquina y viajan hasta que cada uno está en medio de un grupo](../images/01_k_means.png)

*K-means buscando cuatro grupos, paso a paso. De [K-means](01_k_means.ipynb).*

## Tres tipos de problemas

- **Agrupamiento** (*clustering*): ¿qué puntos van juntos? Por ejemplo, grupos de clientes que compran cosas parecidas.
- **Reducción de dimensionalidad**: ¿cómo puedo describir o dibujar datos con muchas columnas usando solo unas pocas?
- **Detección de anomalías**: ¿qué puntos no se parecen a ningún otro?

## Los ejemplos

| Ejemplo | La idea en una frase | Bueno para | Cuidado con |
| --- | --- | --- | --- |
| [K-means](01_k_means.ipynb) | Mover unos centros hasta que cada uno está en medio de sus puntos. | Grupos redondos, muchos datos | Tú eliges el número de grupos, y siempre da una respuesta |
| [Agrupamiento jerárquico](02_hierarchical_clustering.ipynb) | Unir los grupos más cercanos una y otra vez para construir un árbol genealógico. | Ver grupos dentro de grupos | Lento con muchas filas |
| [DBSCAN y HDBSCAN](03_dbscan_hdbscan.ipynb) | Un grupo es una multitud separada por espacio vacío. | Cualquier forma, datos con ruido | DBSCAN necesita un buen radio |
| [Mezclas gaussianas](04_gaussian_mixtures.ipynb) | Cubrir los datos con nubes ovaladas. | Grupos alargados, probabilidades | Tú eliges el número de grupos |
| [Análisis de componentes principales](05_pca.ipynb) | Conservar las pocas direcciones con más dispersión. | Comprimir, limpiar, preparar datos | Solo encuentra direcciones rectas |
| [t-SNE](06_t_sne.ipynb) | Los vecinos en los datos deben ser vecinos en el mapa. | Dibujar datos con muchas columnas | Las distancias y los tamaños del mapa significan poco |
| [Detección de anomalías](07_anomaly_detection.ipynb) | Aprender lo que es normal y señalar el resto. | Fraudes, averías, errores al teclear | Tú decides dónde empieza lo raro |
| [Compresión de los colores de una imagen](08_colour_compression.ipynb) | Pintar una foto con los centros de K-means. | Un uso real del agrupamiento | |

## ¿Qué agrupamiento uso?

```mermaid
flowchart TD
    A[¿Sabes cuántos grupos hay?] -->|Sí| B[¿Son más o menos redondos?]
    A -->|No| C[¿Hay ruido, o las formas son raras?]
    B -->|Sí| D[K-means]
    B -->|No, son alargados| E[Mezclas gaussianas]
    C -->|Sí| F[HDBSCAN]
    C -->|No| G[Agrupamiento jerárquico, y mira el árbol]
```

## ¿Cómo sé si es bueno?

No hay respuestas correctas con las que comparar, así que no hay exactitud. Ayudan tres cosas:

1. **Puntuaciones sin respuestas.** La silueta (en [K-means](01_k_means.ipynb)) y el BIC (en [Mezclas gaussianas](04_gaussian_mixtures.ipynb)) comparan distintos números de grupos.
2. **Estabilidad.** Cambia la semilla aleatoria o quita algunas filas. Los grupos reales no desaparecen.
3. **Significado.** Mira algunos miembros de cada grupo. Si puedes ponerle un nombre al grupo, probablemente es útil.

La mayoría de estos métodos miden distancias, así que [escala tus características](../model_evaluation/04_feature_scaling.ipynb) antes cuando tengan unidades distintas.

## En código

Los métodos tienen los mismos nombres que en el aprendizaje supervisado, pero no hay `y`:

```python
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA

X = load_iris().data

groups = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)
map_2d = PCA(n_components=2).fit_transform(X)
print(groups[:5], map_2d.shape)
```

## Comprueba lo que sabes

Responde al [cuestionario de esta categoría](QUIZ.md).

## Para leer más

Estas páginas están en inglés:

- [El aprendizaje no supervisado en la guía de scikit-learn](https://scikit-learn.org/stable/unsupervised_learning.html)
- [Comparación de algoritmos de agrupamiento con datos de juguete](https://scikit-learn.org/stable/auto_examples/cluster/plot_cluster_comparison.html)
