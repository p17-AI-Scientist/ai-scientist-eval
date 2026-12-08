## Question B — Representation of visual words and vocabulary size in clustering

In the Bag-of-Words dictionary construction described above, the dictionary is obtained by clustering local descriptors (e.g. SIFT vectors) in descriptor space \(\mathbb{R}^D\).

### Visual words with respect to clustering

Each **visual word** is represented by a **cluster center (centroid)** in the same \(D\)-dimensional descriptor space as the local descriptors. If \(K\)-means is used and the clusters are \(C_1,\dots,C_K\), then visual word \(k\) is

\[
c_k=\frac{1}{|C_k|}\sum_{d\in C_k} d \;\in\;\mathbb{R}^D,
\]

where \(C_k\) is the set of training descriptors assigned to cluster \(k\). Thus the visual word is not an individual local descriptor but a representative prototype of a group of similar descriptors. The full dictionary is

\[
\mathcal{V}=\{c_1,\dots,c_K\}.
\]

A local descriptor \(q\) is then quantized to the visual word whose centroid is nearest:

\[
a(q)=\arg\min_{k=1,\dots,K}\|q-c_k\|_2.
\]

Equivalently, the visual words are the learned cluster prototypes/codewords; in \(K\)-means clustering they are the centroids whose within-cluster squared distance to assigned descriptors is minimized.

### Vocabulary size with respect to clustering

The **vocabulary size** is the number of visual words, i.e. the number of clusters used in the clustering:

\[
K=|\mathcal{V}|.
\]

In \(K\)-means, \(K\) is a hyperparameter that fixes the number of centroids/clusters. It is not learned from the data by the basic clustering procedure; it must be chosen in advance, e.g. by validation or by a heuristic. Thus the vocabulary size is represented as the number of cluster centers \(c_1,\dots,c_K\) produced by the clustering, and equivalently as the dimension of the resulting BoW histogram \(\mathbf{h}=(h_1,\dots,h_K)\).
