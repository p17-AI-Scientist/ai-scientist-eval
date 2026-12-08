

**Binary Loss**

In similarity learning, a binary loss operates on pairs of samples $(x_i, x_j)$ annotated with a binary label $y_{ij} \in \{0, 1\}$ indicating whether they are similar ($1$) or dissimilar ($0$). The canonical formulation is the contrastive loss:
$$L_{\text{binary}} = y_{ij} \|f(x_i) - f(x_j)\|^2 + (1 - y_{ij}) \max(0, m - \|f(x_i) - f(x_j)\|)^2$$
where $f(\cdot)$ is the learned embedding function and $m > 0$ is a margin parameter.

**Rigorous Reasoning:** This loss directly enforces the metric learning objective by treating similarity and dissimilarity constraints independently. For similar pairs ($y_{ij}=1$), the squared Euclidean term minimizes intra-class variance by pulling embeddings toward zero distance. For dissimilar pairs ($y_{ij}=0$), the hinge term enforces inter-class separation by pushing embeddings beyond margin $m$. While conceptually straightforward, binary loss ignores the relative ordering of similarities across the dataset. Furthermore, it suffers from the trivial sample problem: randomly sampled pairs are often either already close or already far apart, yielding vanishing gradients and computationally inefficient optimization. As a result, pure binary loss typically requires explicit negative sampling or adaptive margin scaling to learn highly discriminative embeddings.

---

**Triplet Loss**

The triplet loss operates on ordered triplets $(x_a, x_p, x_n)$ consisting of an anchor, a positive sample (similar to the anchor), and a negative sample (dissimilar to the anchor). It is defined as:
$$L_{\text{triplet}}(x_a, x_p, x_n) = \max(0, \|f(x_a) - f(x_p)\| - \|f(x_a) - f(x_n)\| + m)$$

**Rigorous Reasoning:** Unlike pairwise binary loss, triplet loss explicitly models relative similarity structure by enforcing the geometric constraint $d(a, p) + m \leq d(a, n)$. This hinge formulation ensures that the embedding space clusters similar items while maintaining a strict buffer between dissimilar classes. The loss is non-zero only when the margin is violated, which naturally concentrates gradient updates on "hard" triplets that violate the ordering constraint and provide the most discriminative information. By optimizing relative distances rather than absolute pairwise distances, triplet loss induces a more well-separated cluster structure and guarantees local convexity around each class. In practice, it is combined with dynamic triplet mining strategies to iteratively sample informative anchors, positives, and negatives, yielding superior discrimination, better generalization, and faster convergence compared to binary losses.