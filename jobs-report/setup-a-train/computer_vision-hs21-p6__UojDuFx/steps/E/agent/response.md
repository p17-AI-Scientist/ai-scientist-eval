

**Binary Loss in Similarity Learning**
A binary loss is a supervised objective that operates on image pairs $\{x_i, x_j\}$ paired with a binary label $y_{ij} \in \{0, 1\}$, indicating whether the two samples are similar or dissimilar. It is typically formulated as a pairwise margin or contrastive loss. A canonical formulation is:
\[
\mathcal{L}_{\text{binary}} = y_{ij} \cdot d(f(x_i), f(x_j))^2 + (1 - y_{ij}) \cdot \max\left(0, m - d(f(x_i), f(x_j))\right)^2
\]
where $f(\cdot)$ is the embedding network, $d(\cdot,\cdot)$ is a distance metric (usually $\ell_2$), and $m > 0$ is a margin threshold.

**Rigorous Reasoning:** The binary loss directly encodes metric learning constraints by minimizing inter-class distances and penalizing violations of the margin for intra-class distances. Geometrically, it shapes the embedding space so that similar points are contracted toward each other while dissimilar points are repelled beyond distance $m$. From an optimization perspective, it minimizes the empirical risk over the pair distribution, providing a differentiable surrogate for the non-convex similarity preservation objective. However, optimizing over all $O(N^2)$ pairs is computationally prohibitive for large datasets, and without margin annealing or negative sampling, gradients are often dominated by easy pairs. This can lead to slow convergence or degenerate embeddings (e.g., all points collapsing to a single point or scattering uniformly) because the loss does not enforce a relative distance ordering.

**Triplet Loss in Similarity Learning**
A triplet loss operates on ordered triplets $\{(x_a, x_p, x_n)\}$ consisting of an anchor $x_a$, a positive sample $x_p$ (same class as anchor), and a negative sample $x_n$ (different class). It is defined as:
\[
\mathcal{L}_{\text{triplet}} = \max\left(0, \, d(f(x_a), f(x_p)) - d(f(x_a), f(x_n)) + \alpha\right)
\]
where $\alpha > 0$ is a margin parameter.

**Rigorous Reasoning:** Unlike binary loss, which enforces absolute distance thresholds, triplet loss enforces a relative geometric ordering: the distance to the positive must be strictly smaller than the distance to the negative by at least $\alpha$. This relative constraint is mathematically crucial because it is invariant to uniform scaling of the embedding space, thereby preventing the pathological collapse of all embeddings to a single point—a known failure mode of unconstrained pairwise minimization. By framing the objective as a comparison of distances, the gradient explicitly pulls the positive embedding toward the anchor while pushing the negative away, creating a well-conditioned optimization landscape with a clear descent direction. In practice, triplet loss is optimized with online hard triplet mining, which focuses gradient updates on triplets where the current margin is violated. This concentrates computational budget on ambiguous cases, yielding highly discriminative, margin-hardened feature representations that generalize robustly in downstream tracking and retrieval pipelines.