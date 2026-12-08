# Question A — Bag-of-Words Dictionary Construction and Query Representation

## 1. Dictionary construction from training images

Given a representative set of training images \(\mathcal{I}=\{I_1,\dots,I_N\}\):

1. **Local feature detection and description.**  
   For each training image \(I_i\), detect a set of local interest regions/points, e.g. using Harris, Hessian, or Difference-of-Gaussians. Around each detected point, compute a local descriptor such as SIFT:
   \[
   I_i \;\longmapsto\; \{d_{i,1}, d_{i,2}, \dots, d_{i,n_i}\},
   \qquad d_{i,j}\in\mathbb{R}^D.
   \]
   Here \(D\) is the descriptor dimension, e.g. \(D=128\) for SIFT.

2. **Collect descriptors.**  
   Pool all descriptors from all training images into one large descriptor set:
   \[
   \mathcal{D}=\bigcup_{i=1}^{N}\{d_{i,1},\dots,d_{i,n_i}\}
   =\{d_1,\dots,d_M\}.
   \]
   The individual image identity is typically discarded at this stage; the dictionary describes visual appearance, not whole images.

3. **Cluster descriptors into visual words.**  
   Choose a vocabulary size \(K\), i.e. the number of visual words. Apply a clustering algorithm such as \(K\)-means to \(\mathcal{D}\). \(K\)-means partitions the descriptors into \(K\) clusters and returns \(K\) cluster centers
   \[
   c_1,\dots,c_K\in\mathbb{R}^D.
   \]
   Each center \(c_k\) is a **visual word** or **codeword**. The set
   \[
   \mathcal{V}=\{c_1,\dots,c_K\}
   \]
   is the visual dictionary / codebook.

   Equivalently, \(K\)-means seeks centers minimizing
   \[
   \sum_{m=1}^{M}\min_{k=1,\dots,K}\|d_m-c_k\|_2^2.
   \]

The quality of the dictionary depends on the representativeness of the training images, the local descriptor, and the choice of \(K\). A small \(K\) gives coarse quantization; a large \(K\) gives more discriminative words but risks overfitting and sparse histograms.

## 2. BoW representation of a query image

Given the learned dictionary \(\mathcal{V}=\{c_1,\dots,c_K\}\) and a query image \(Q\):

1. **Extract local descriptors.**  
   Detect local features in \(Q\) and compute descriptors in the same way as during dictionary construction:
   \[
   Q \;\longmapsto\; \{q_1,\dots,q_n\},
   \qquad q_j\in\mathbb{R}^D.
   \]
   The descriptor type and parameters must match those used for the dictionary.

2. **Quantize each descriptor to a visual word.**  
   For every query descriptor \(q_j\), find the nearest codeword:
   \[
   a_j=\arg\min_{k=1,\dots,K}\|q_j-c_k\|_2.
   \]
   Thus \(q_j\) is assigned to visual word \(a_j\in\{1,\dots,K\}\).

3. **Build the histogram.**  
   Count how many descriptors are assigned to each visual word:
   \[
   h_k=\#\{j: a_j=k\},\qquad k=1,\dots,K.
   \]
   The BoW representation of the query image is
   \[
   \mathbf{h}=(h_1,\dots,h_K)\in\mathbb{N}^K.
   \]

4. **Normalization (usual practice).**  
   Raw counts depend on the number of detected features. A common normalization is
   \[
   \hat h_k=\frac{h_k}{\sum_{\ell=1}^{K}h_\ell}
   \]
   so that \(\sum_k \hat h_k=1\). Alternatively, one may use \(L_2\)-normalization or tf-idf weighting:
   \[
   \hat h_k=\frac{h_k}{\sum_\ell h_\ell}\,
   \log\frac{N}{n_k},
   \]
   where \(n_k\) is the number of training images containing visual word \(k\). The resulting vector \(\hat{\mathbf{h}}\) is used as the query's BoW feature for classification or retrieval.

In short, the dictionary is obtained by clustering local descriptors from training images into \(K\) visual words; a query image is represented by the histogram of nearest-visual-word assignments of its own local descriptors.
