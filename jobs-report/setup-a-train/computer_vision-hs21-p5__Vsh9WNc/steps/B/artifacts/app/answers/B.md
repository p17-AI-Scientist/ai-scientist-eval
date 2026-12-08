## Visual words in relation to clustering

In the clustering step, a **visual word** is represented by a **cluster centroid** in the descriptor space. If \(k\)-means is used, each cluster \(C_k\) has a centroid

\[
\mu_k=\frac{1}{|C_k|}\sum_{x\in C_k} x,
\]

where \(x\in\mathbb{R}^d\) are local descriptors and \(C_k\) is the set of descriptors assigned to cluster \(k\). Thus the visual word is not an image patch itself, but the representative descriptor vector \(\mu_k\) of a cluster of similar local descriptors.

The dictionary is therefore

\[
D=\{\mu_1,\dots,\mu_K\},
\]

where each \(\mu_k\) is one visual word.

## Vocabulary size in relation to clustering

The **vocabulary size** is the number of clusters used in clustering:

\[
K = \text{number of clusters} = \text{number of centroids} = \text{number of visual words}.
\]

It is a hyperparameter chosen before running the clustering algorithm. In \(k\)-means, one specifies \(K\), and the algorithm partitions the descriptor set into \(K\) clusters, producing \(K\) centroids. Consequently, \(K\) also determines the length of the BoW histogram: each image is represented by a \(K\)-dimensional vector.
