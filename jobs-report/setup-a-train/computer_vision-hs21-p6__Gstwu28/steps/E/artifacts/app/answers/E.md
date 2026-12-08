### Binary loss

In similarity learning we learn an embedding \(f(x)\in\mathbb R^d\) so that similar inputs have embeddings close together and dissimilar inputs have embeddings far apart.

A **binary loss** is a pairwise loss. For a pair of inputs \((x_i,x_j)\) we have a binary label
\[
y_{ij}=
\begin{cases}
1, & x_i \text{ and } x_j \text{ are similar},\\
0, & x_i \text{ and } x_j \text{ are dissimilar}.
\end{cases}
\]
The model outputs a similarity score, for example the distance
\[
d_{ij}=\|f(x_i)-f(x_j)\|,
\]
or a similarity \(s_{ij}=\langle f(x_i),f(x_j)\rangle\). The binary loss penalizes the wrong binary decision.

A common form is the **contrastive loss**:
\[
L_{\text{bin}}
=
y_{ij}\,d_{ij}^2
+
(1-y_{ij})\max(0,m-d_{ij})^2,
\]
where \(m>0\) is a margin. If the pair is similar, the loss pulls the embeddings together by minimizing \(d_{ij}\). If the pair is dissimilar, the loss pushes them apart until \(d_{ij}\ge m\); beyond the margin there is no penalty. Equivalently, one may use a sigmoid probability and binary cross-entropy:
\[
p_{ij}=\sigma(s_{ij}),\qquad
L_{\text{bin}}
=
-\bigl[y_{ij}\log p_{ij}+(1-y_{ij})\log(1-p_{ij})\bigr].
\]
Thus a binary loss treats similarity as a two-class problem: each pair is either “same” or “different.”

### Triplet loss

A **triplet loss** uses three inputs:
\[
(a,p,n),
\]
where \(a\) is the anchor, \(p\) is a positive example of the same identity/class as \(a\), and \(n\) is a negative example of a different identity/class. The goal is to make the anchor-positive distance smaller than the anchor-negative distance by at least a margin \(m\):
\[
d(a,p)+m < d(a,n).
\]
The corresponding triplet loss is
\[
L_{\text{tri}}
=
\max\bigl(0,\; d(a,p)-d(a,n)+m\bigr),
\]
often with squared distances:
\[
L_{\text{tri}}
=
\max\bigl(0,\; \|f(a)-f(p)\|^2-\|f(a)-f(n)\|^2+m\bigr).
\]
If \(d(a,p)+m\le d(a,n)\), the triplet is already satisfied and the loss is zero. Otherwise, the loss is positive and gradients move \(a\) closer to \(p\) and/or farther from \(n\).

The key difference is that a binary loss constrains each pair independently to be similar or dissimilar, while a triplet loss constrains the **relative ordering** of distances: the positive must be closer than the negative by a margin. Triplets are therefore ranking constraints and can be more informative for fine-grained similarity, whereas binary losses require explicit pairwise same/different labels.
