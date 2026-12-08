

### Visual Word Representation
In the context of the clustering process, each **visual word** is represented as a **cluster centroid** (or cluster center).

*   **Reasoning:** The dictionary construction involves a clustering algorithm (typically $k$-means) that partitions the set of all extracted feature descriptors into a fixed number of groups. The algorithm iteratively updates the centroids to minimize the sum of squared Euclidean distances between descriptors and their assigned cluster centers. The optimal centroid $\boldsymbol{\mu}_k$ for a cluster $C_k$ is the mean of all descriptors in that cluster:
    $$ \boldsymbol{\mu}_k = \frac{1}{|C_k|} \sum_{\mathbf{x} \in C_k} \mathbf{x} $$
    Thus, each visual word corresponds to a $d$-dimensional vector in the feature space that represents the central tendency of a group of similar local features.

### Vocabulary Size Representation
The **vocabulary size** is represented by the integer hyperparameter **$K$**, which specifies the number of clusters.

*   **Reasoning:** The vocabulary size determines the granularity of the visual codebook used for feature quantization. This is determined *a priori* during the training phase by setting the parameter $K$, which instructs the clustering algorithm to form exactly $K$ clusters. The final vocabulary consists of the set of these $K$ centroids $\{\boldsymbol{\mu}_1, \dots, \boldsymbol{\mu}_K\}$.