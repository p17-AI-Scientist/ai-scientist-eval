

### Dictionary Construction

Given a training set of representative images $\mathcal{D} = \{I_1, I_2, \dots, I_N\}$, the visual vocabulary (dictionary) is constructed through the following pipeline:

1. **Local Feature Extraction**: From each training image $I_i$, extract dense or sparse local descriptors (e.g., SIFT, SURF, ORB). Let $\mathcal{X}_i = \{\mathbf{x}_{i,1}, \dots, \mathbf{x}_{i,m_i}\}$ denote the set of $d$-dimensional descriptor vectors for image $I_i$.
2. **Descriptor Pooling**: Aggregate all descriptors across the entire training set into a single large dataset:
   $$\mathcal{X} = \bigcup_{i=1}^N \mathcal{X}_i$$
   This pooled collection captures the recurring appearance patterns across the dataset.
3. **Clustering (Visual Word Generation)**: Apply a clustering algorithm, typically $k$-means with a pre-specified number of clusters $K$, to $\mathcal{X}$. The algorithm minimizes the within-cluster sum of squared Euclidean distances:
   $$\min_{\{\boldsymbol{\mu}_k\}_{k=1}^K} \sum_{k=1}^K \sum_{\mathbf{x} \in C_k} \|\mathbf{x} - \boldsymbol{\mu}_k\|_2^2$$
   where $C_k$ is the set of descriptors assigned to cluster $k$. The algorithm iterates between assignment and centroid update steps until convergence.
4. **Dictionary Definition**: The final cluster centers $\{\boldsymbol{\mu}_1, \boldsymbol{\mu}_2, \dots, \boldsymbol{\mu}_K\}$ form the visual vocabulary $\mathcal{V}$. Each center represents a discrete "visual word" that quantizes the continuous descriptor space.

---

### BoW Representation for a Query Image

Given a query image $I_q$ and a pre-constructed reference dictionary $\mathcal{V}$, its BoW representation is obtained as follows:

1. **Feature Extraction**: Extract local descriptors from $I_q$: $\mathcal{X}_q = \{\mathbf{y}_1, \dots, \mathbf{y}_M\}$.
2. **Hard Quantization (Assignment)**: Assign each descriptor $\mathbf{y}_m \in \mathcal{X}_q$ to its nearest visual word in $\mathcal{V}$ based on Euclidean distance:
   $$w(\mathbf{y}_m) = \arg\min_{k \in \{1,\dots,K\}} \|\mathbf{y}_m - \boldsymbol{\mu}_k\|_2$$
   This step maps continuous local features to discrete vocabulary indices.
3. **Histogram Construction**: Count the occurrences of each visual word to form a $K$-dimensional histogram:
   $$h_k = \sum_{m=1}^M \mathbb{I}(w(\mathbf{y}_m) = k), \quad k=1,\dots,K$$
   where $\mathbb{I}(\cdot)$ is the indicator function. The histogram captures the frequency distribution of visual words in the image, providing a translation- and scale-invariant summary.
4. **Normalization**: Apply post-processing normalization to the histogram $\mathbf{h} = [h_1, \dots, h_K]^\top$ to mitigate lighting changes, background clutter, and varying numbers of detected features. A common strategy is:
   - L1 normalization: $\mathbf{h} \leftarrow \mathbf{h} / \|\mathbf{h}\|_1$
   - Optional square-root compression and L2 normalization: $\mathbf{h} \leftarrow \sqrt{\mathbf{h}} / \|\sqrt{\mathbf{h}}\|_2$
5. **Final Representation**: The normalized histogram $\mathbf{h} \in \mathbb{R}^K$ constitutes the Bag-of-Words vector for $I_q$. This fixed-length vector can be directly fed into a classifier (e.g., SVM, logistic regression) for object recognition.