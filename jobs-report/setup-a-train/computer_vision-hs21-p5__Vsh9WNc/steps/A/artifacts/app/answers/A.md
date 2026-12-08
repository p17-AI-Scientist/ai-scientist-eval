# Bag-of-Words Representation

## 1. Dictionary construction

Given a training set of representative images:

1. **Extract local features.**  
   For every training image, detect local regions/keypoints and compute a descriptor for each region, e.g. SIFT descriptors. Let the descriptor dimension be \(d\), so each descriptor is a vector
   \[
   x \in \mathbb{R}^d.
   \]
   Descriptors may be sampled densely or at interest points.

2. **Collect descriptors.**  
   Gather all descriptors from all training images into one large set
   \[
   X = \{x_1,\dots,x_N\}.
   \]
   For large datasets, a random subset of descriptors is often used for efficiency.

3. **Cluster descriptors into visual words.**  
   Choose a vocabulary size \(K\). Run a clustering algorithm such as \(k\)-means on \(X\), finding centroids
   \[
   \mu_1,\dots,\mu_K \in \mathbb{R}^d
   \]
   that minimize the within-cluster sum of squared distances:
   \[
   \sum_{j=1}^N \min_{k=1,\dots,K} \|x_j-\mu_k\|_2^2.
   \]
   Each centroid \(\mu_k\) is a **visual word**.

4. **Form the dictionary.**  
   The reference dictionary is
   \[
   D = \{\mu_1,\dots,\mu_K\}.
   \]
   It represents a learned vocabulary of prototypical local appearance patterns. The dictionary is built once from training data and then fixed for later images.

## 2. BoW representation of a query image

Given a query image and the reference dictionary \(D\):

1. **Extract local descriptors** from the query image using the same detector and descriptor as in dictionary construction.

2. **Quantize each descriptor to a visual word.**  
   For each query descriptor \(x\), assign it to the nearest dictionary word:
   \[
   a(x) = \arg\min_{k=1,\dots,K} \|x-\mu_k\|_2.
   \]
   This maps the descriptor to visual-word index \(a(x)\in\{1,\dots,K\}\).

3. **Build a histogram.**  
   Count how many query descriptors are assigned to each visual word. The BoW vector is
   \[
   h = (h_1,\dots,h_K),
   \qquad
   h_k = \#\{x \text{ in query}: a(x)=k\}.
   \]
   Equivalently, \(h_k\) is the frequency of the \(k\)-th visual word in the query image.

4. **Normalize the histogram.**  
   To reduce sensitivity to image size or the number of detected features, normalize \(h\), e.g.
   \[
   \hat h = \frac{h}{\|h\|_1}
   \quad\text{or}\quad
   \hat h = \frac{h}{\|h\|_2}.
   \]
   Optionally, use tf-idf weighting based on visual-word frequencies in the training set.

The resulting normalized vector \(\hat h\in\mathbb{R}^K\) is the **Bag-of-Words representation** of the query image. It records which visual words occur and how often, while discarding their spatial arrangement.
