## Question B: Visual Words and Vocabulary Size in Clustering

### How are “visual words” represented with regard to clustering?

In the clustering step, each **visual word** is represented by a **cluster centre**, also called a **centroid** or **codevector**, in the same \(d\)-dimensional descriptor space as the local descriptors.

If \(k\)-means is used, let the descriptors assigned to cluster \(k\) be
\[
S_k = \{\mathbf{x} : \|\mathbf{x}-\mathbf{c}_k\|_2 \le \|\mathbf{x}-\mathbf{c}_j\|_2 \ \forall j\}.
\]
Then the visual word \(\mathbf{c}_k\) is the mean of the descriptors in that cluster:
\[
\mathbf{c}_k = \frac{1}{|S_k|}\sum_{\mathbf{x}\in S_k}\mathbf{x}.
\]
Thus a visual word is not a symbolic label such as “word 7”; it is a concrete vector
\[
\mathbf{c}_k \in \mathbb{R}^d
\]
that represents the average local appearance of the descriptors grouped into cluster \(k\). For example, with SIFT descriptors, each visual word is a 128-dimensional vector.

During encoding, a new descriptor \(\mathbf{y}\) is represented by the index of its nearest visual word:
\[
q(\mathbf{y}) = \arg\min_{k\in\{1,\dots,K\}} \|\mathbf{y}-\mathbf{c}_k\|_2.
\]
So the clustering determines both the set of visual-word vectors \(\{\mathbf{c}_1,\dots,\mathbf{c}_K\}\) and the quantization rule that maps descriptors to those words.

### How is the vocabulary size represented with regard to clustering?

The **vocabulary size** is the number of visual words in the dictionary. In clustering terms, it is the **number of clusters**:
\[
K = |\mathcal{D}| = |\{\mathbf{c}_1,\dots,\mathbf{c}_K\}|.
\]
For \(k\)-means, \(K\) is the chosen number of centroids. It is also the dimension of the resulting BoW histogram:
\[
\mathbf{h} = (h_1,\dots,h_K) \in \mathbb{R}^K.
\]
Therefore, increasing the vocabulary size means increasing the number of clusters, which gives a finer quantization of descriptor space and a longer BoW histogram. The value of \(K\) is a design parameter, often selected experimentally or by validation, e.g. using the elbow method or recognition performance on held-out data.
