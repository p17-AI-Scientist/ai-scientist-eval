

```markdown
\section*{Question A: Bag-of-Words (BoW) Approach}

\subsection*{1. Dictionary Construction}
Given a representative set of training images $\mathcal{I} = \{I_1, I_2, \dots, I_N\}$, the visual vocabulary (dictionary) is constructed through the following rigorous steps:

\begin{enumerate}
    \item \textbf{Local Feature Extraction:} For each training image $I_i \in \mathcal{I}$, detect local keypoints and compute invariant local feature descriptors (e.g., SIFT, SURF, or ORB). Let $\mathbf{f}_{i,j} \in \mathbb{R}^d$ denote the $d$-dimensional descriptor vector for the $j$-th keypoint in $I_i$.
    \item \textbf{Descriptor Pooling:} Aggregate all extracted descriptors from all training images into a single large dataset $\mathcal{D} = \{\mathbf{f}_{i,j}\}$. This pooled dataset contains $M$ vectors, where $M = \sum_{i=1}^N M_i$ and $M_i$ is the number of keypoints in $I_i$. Pooling ensures the dictionary captures the global appearance statistics of the visual domain.
    \item \textbf{Clustering (k-means):} Apply the k-means clustering algorithm to $\mathcal{D}$ to group visually similar descriptors into $K$ clusters. K-means iteratively minimizes the intra-cluster sum of squared errors:
    $$ E = \sum_{k=1}^K \sum_{\mathbf{f} \in C_k} \|\mathbf{f} - \boldsymbol{\mu}_k\|_2^2 $$
    where $C_k$ is the set of descriptors assigned to cluster $k$, and $\boldsymbol{\mu}_k \in \mathbb{R}^d$ is the cluster centroid. The algorithm converges when cluster assignments stabilize. Clustering serves as a vector quantization step, mapping continuous feature space to a discrete symbolic space.
    \item \textbf{Forming the Visual Vocabulary:} The $K$ resulting centroids $\mathcal{V} = \{\boldsymbol{\mu}_1, \boldsymbol{\mu}_2, \dots, \boldsymbol{\mu}_K\}$ constitute the reference dictionary. Each centroid $\boldsymbol{\mu}_k$ acts as a prototype representing a ``visual word''.
\end{enumerate}

\subsection*{2. Obtaining the BoW Representation of a Query Image}
Given a pre-constructed reference dictionary $\mathcal{V}$ and a new query image $I_q$, its BoW representation is derived as follows:

\begin{enumerate}
    \item \textbf{Feature Extraction:} Detect keypoints in $I_q$ and compute their local descriptors, yielding a set $\mathcal{D}_q = \{\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_L\}$, where $L$ is the number of keypoints in $I_q$.
    \item \textbf{Quantization (Assignment):} Map each continuous descriptor $\mathbf{q}_l \in \mathcal{D}_q$ to its nearest visual word in $\mathcal{V}$ using the Euclidean distance metric:
    $$ k^* = \arg\min_{k \in \{1, \dots, K\}} \|\mathbf{q}_l - \boldsymbol{\mu}_k\|_2 $$
    This assignment step discretizes the local features, making the representation robust to minor geometric distortions and noise while preserving key appearance cues.
    \item \textbf{Histogram Construction:} Initialize a histogram vector $\mathbf{h} \in \mathbb{R}^K$ with zero bins. For each assigned descriptor, increment the corresponding bin index $k^*$:
    $$ h_{k^*} \leftarrow h_{k^*} + 1 \quad \forall l = 1, \dots, L $$
    The histogram $\mathbf{h}$ encodes the frequency of occurrence of each visual word in the query image. By design, this step ignores spatial layout (hence the ``Bag-of-Words'' terminology), producing a fixed-length vector regardless of image resolution or keypoint count.
    \item \textbf{Normalization and Weighting (Post-processing):} Raw counts are often suboptimal for classification due to scale variations and the presence of uninformative common words. Therefore, two standard refinements are applied:
    \begin{itemize}
        \item \textit{TF-IDF Weighting:} Multiply each bin by $\log\left(\frac{N}{1 + \text{df}_k}\right)$, where $N$ is the total number of training images and $\text{df}_k$ is the number of images containing visual word $k$. This down-weights frequent but uninformative words and up-weights rare, discriminative words.
        \item \textit{$L_2$ Normalization:} Normalize the resulting vector: $\mathbf{h}_{\text{final}} = \mathbf{h}_{\text{weighted}} / \|\mathbf{h}_{\text{weighted}}\|_2$. This mitigates variations in the number of detected keypoints across images and aligns the feature space with the assumptions of linear classifiers (e.g., SVMs) using linear or RBF kernels.
    \end{itemize}
\end{enumerate}

The final vector $\mathbf{h}_{\text{final}}$ constitutes the fixed-length BoW feature representation of $I_q$, ready for downstream object recognition tasks.
```