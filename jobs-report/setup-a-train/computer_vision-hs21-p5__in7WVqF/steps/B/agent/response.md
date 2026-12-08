

```markdown
## Visual Words and Vocabulary Size Representation

In the context of the Bag-of-Words (BoW) approach and the clustering process (typically using k-means), the representations are defined as follows:

### 1. Representation of Visual Words
Each "visual word" is represented by the **centroid** (mean vector) of its corresponding cluster in the $d$-dimensional feature space. 

During the clustering process, descriptors are partitioned into disjoint sets (clusters). For any given cluster $C_k$, the visual word corresponding to that cluster is the vector $\boldsymbol{\mu}_k \in \mathbb{R}^d$, which is calculated as the arithmetic mean of all feature descriptors $\mathbf{f}$ assigned to that cluster:

$$
\boldsymbol{\mu}_k = \frac{1}{|C_k|} \sum_{\mathbf{f} \in C_k} \mathbf{f}
$$

Here, $|C_k|$ denotes the number of descriptors in cluster $k$. These centroids $\boldsymbol{\mu}_k$ serve as the discrete prototypes that represent continuous regions of the feature space.

### 2. Representation of Vocabulary Size
The vocabulary size is represented by the integer **$K$**, which is the number of clusters defined in the clustering algorithm. 

The hyperparameter $K$ dictates the cardinality of the visual vocabulary $\mathcal{V}$. If $K$ clusters are formed, the resulting vocabulary contains exactly $K$ visual words, and the dimensionality of the BoW histogram representation for any image is fixed at $K$ dimensions.

$$ |\mathcal{V}| = K $$
```