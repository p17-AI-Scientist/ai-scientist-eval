

## Dictionary Construction Process

Given a training set $\mathcal{D} = \{I_1, I_2, \dots, I_N\}$, the Bag-of-Words (BoW) dictionary is constructed through the following pipeline:

1. **Local Feature Extraction:** For each training image, detect local keypoints and compute high-dimensional descriptors (e.g., SIFT, SURF, or CNN-based patches). Let the aggregated set of all descriptors across the training set be $\mathcal{X} = \{x_1, x_2, \dots, x_M\}$, where each $x_j \in \mathbb{R}^d$. Since local descriptors are largely invariant to translation, scale, and rotation, this step captures recurring local appearance patterns independent of viewpoint or position.

2. **Clustering for Visual Words:** The large, unstructured pool $\mathcal{X}$ is partitioned into $V$ clusters using an algorithm such as $k$-means. The clustering solves the following optimization problem:
   $$
   \min_{\{\mu_k\}_{k=1}^V, \{S_k\}} \sum_{k=1}^V \sum_{x \in S_k} \|x - \mu_k\|_2^2
   $$
   where $\mu_k \in \mathbb{R}^d$ is the cluster center and $S_k$ is the set of descriptors assigned to cluster $k$. The algorithm iteratively alternates between an assignment step ($S_k = \{x \in \mathcal{X} : \|x - \mu_k\| \leq \|x - \mu_j\| \ \forall j\}$) and an update step ($\mu_k = \frac{1}{|S_k|} \sum_{x \in S_k} x$) until convergence.

3. **Dictionary Formation:** The resulting cluster centers $\mathcal{W} = \{\mu_1, \mu_2, \dots, \mu_V\}$ constitute the visual vocabulary (dictionary). Each center $\mu_k$ represents a "visual word" that encodes a prototypical local appearance pattern. The vocabulary size $V$ is a hyperparameter that balances discriminative capacity against memory and computational overhead.

## BoW Representation for a Query Image

Given a reference dictionary $\mathcal{W} = \{\mu_1, \dots, \mu_V\}$ and a query image $I_q$, the BoW representation is obtained as follows:

1. **Feature Extraction:** Detect keypoints in $I_q$ and compute descriptors $\mathcal{X}_q = \{x_{q,1}, \dots, x_{q,M_q}\}$.

2. **Codebook Quantization:** Each descriptor $x_{q,i}$ is mapped to its nearest visual word in $\mathcal{W}$ using a distance metric (typically Euclidean):
   $$
   k_i = \arg\min_{j \in \{1,\dots,V\}} \|x_{q,i} - \mu_j\|_2^2
   $$
   This hard-assignment step quantizes the continuous descriptor space into discrete visual word indices. (In practice, soft-assignment via Gaussian kernel weighting can be used to preserve local neighborhood structure, but hard assignment is the standard baseline.)

3. **Histogram Aggregation:** A $V$-dimensional histogram $h \in \mathbb{R}^V$ is constructed by counting occurrences of each visual word:
   $$
   h_k = \sum_{i=1}^{M_q} \mathbb{I}(k_i = k), \quad k = 1, \dots, V
   $$
   where $\mathbb{I}(\cdot)$ is the indicator function. This histogram constitutes the raw BoW representation. By design, BoW discards precise spatial layout information, treating the image as an unordered "bag" of local appearances, which yields invariance to geometric transformations and viewpoint changes.

4. **Normalization and Weighting:** To improve classifier robustness, the histogram is typically L1-normalized ($h \leftarrow h / \|h\|_1$) to mitigate variation in the number of detected keypoints across images. Additionally, Term Frequency-Inverse Document Frequency (TF-IDF) weighting is standardly applied to suppress visual words that appear frequently across many categories (low discriminability) and amplify category-specific words:
   $$
   h_k \leftarrow h_k \cdot \log\left(\frac{N}{\text{df}_k}\right)
   $$
   where $N$ is the total number of training images and $\text{df}_k$ is the number of training images containing visual word $k$.

The final normalized and weighted histogram serves as a fixed-length, order-invariant feature vector that can be directly fed into standard discriminative models (e.g., linear SVM, Softmax regression) for object classification or recognition.