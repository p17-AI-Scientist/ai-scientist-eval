# Question A: Bag-of-Words Dictionary Construction and Query Representation

## 1. Dictionary construction from training images

Given a representative set of training images, the Bag-of-Words (BoW) dictionary is constructed as follows.

1. **Extract local features.**  
   For each training image, detect local interest points or sample patches densely, and compute a local descriptor at each location, e.g. SIFT, SURF, ORB, or another invariant descriptor. Let the descriptor extracted from image \(i\) at location \(j\) be
   \[
   \mathbf{x}_{ij} \in \mathbb{R}^d.
   \]
   Typically \(d=128\) for SIFT.

2. **Collect descriptors into a descriptor set.**  
   Gather descriptors from all training images:
   \[
   \mathcal{X} = \{\mathbf{x}_{ij} : i \in \text{training images},\; j \in \text{descriptors in image } i\}.
   \]
   Because this set can be very large, one often randomly samples a fixed number of descriptors before clustering.

3. **Cluster descriptors to form visual words.**  
   Apply a clustering algorithm, most commonly \(k\)-means, to \(\mathcal{X}\). Choose the number of clusters \(K\), which is the dictionary size. The \(k\)-means algorithm finds cluster centres
   \[
   \mathbf{c}_1,\dots,\mathbf{c}_K \in \mathbb{R}^d
   \]
   minimizing the within-cluster sum of squared distances
   \[
   \sum_{\mathbf{x}\in\mathcal{X}}
   \min_{k\in\{1,\dots,K\}}
   \|\mathbf{x}-\mathbf{c}_k\|_2^2.
   \]
   Each cluster centre \(\mathbf{c}_k\) is a **visual word**, and the set
   \[
   \mathcal{D} = \{\mathbf{c}_1,\dots,\mathbf{c}_K\}
   \]
   is the **visual dictionary** or **codebook**.

4. **Optionally refine or weight the dictionary.**  
   One may use other clustering methods, hierarchical \(k\)-means, or learn a vocabulary with more sophisticated encoding. In basic BoW, however, the dictionary is simply the set of \(K\) cluster centres.

Thus, the dictionary is obtained by clustering a large collection of local descriptors from representative training images; each cluster represents a frequently occurring local appearance pattern.

## 2. BoW representation of a query image

Given a reference dictionary
\[
\mathcal{D} = \{\mathbf{c}_1,\dots,\mathbf{c}_K\},
\]
the BoW representation of a query image is computed as follows.

1. **Extract local descriptors from the query image.**  
   Detect and describe local features in the query image exactly as was done for the training images:
   \[
   \{\mathbf{y}_1,\dots,\mathbf{y}_M\},
   \qquad \mathbf{y}_m \in \mathbb{R}^d.
   \]

2. **Assign each descriptor to its nearest visual word.**  
   For each query descriptor \(\mathbf{y}_m\), find the closest dictionary centre:
   \[
   q_m = \arg\min_{k\in\{1,\dots,K\}}
   \|\mathbf{y}_m-\mathbf{c}_k\|_2.
   \]
   The descriptor is then represented by visual word \(q_m\). This is called **vector quantization** or **encoding**.

3. **Build a histogram over visual words.**  
   Count how many query descriptors are assigned to each visual word:
   \[
   h_k = \#\{m : q_m = k\},
   \qquad k=1,\dots,K.
   \]
   The resulting vector
   \[
   \mathbf{h} = (h_1,\dots,h_K)
   \]
   is the raw BoW histogram of the query image.

4. **Normalize the histogram.**  
   To reduce the effect of image size and the number of detected features, normalize the histogram, for example by its \(L_1\) norm:
   \[
   \hat{h}_k = \frac{h_k}{\sum_{j=1}^K h_j}.
   \]
   Alternatively, one may apply \(L_2\) normalization or a term-frequency/inverse-document-frequency (tf-idf) weighting, where visual words that are frequent in the whole training set receive lower weight.

The final normalized histogram \(\hat{\mathbf{h}}\in\mathbb{R}^K\) is the BoW representation of the query image. It can then be compared with BoW representations of training images or class models using a similarity measure such as cosine similarity, histogram intersection, or a classifier such as an SVM.
