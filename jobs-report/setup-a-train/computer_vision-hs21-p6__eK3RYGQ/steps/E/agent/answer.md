### Binary loss (pairwise similarity loss)

For similarity learning we learn an embedding \(f(x)\in\mathbb R^d\). A **binary loss** uses pairs of samples with a binary label indicating whether they are similar or dissimilar:
\[
(x_i,x_j),\qquad y_{ij}\in\{0,1\},
\]
where \(y_{ij}=1\) means “same/similar” and \(y_{ij}=0\) means “different/dissimilar.”

A common form is the contrastive/margin loss
\[
L_{\text{bin}}(i,j)
=
y_{ij}\,\|f(x_i)-f(x_j)\|^2
+
(1-y_{ij})\,
\max\!\bigl(0,\;m-\|f(x_i)-f(x_j)\|\bigr)^2,
\]
or the hinge version
\[
L_{\text{bin}}(i,j)
=
y_{ij}\,\|f(x_i)-f(x_j)\|^2
+
(1-y_{ij})\,
\max\!\bigl(0,\;m-\|f(x_i)-f(x_j)\|\bigr).
\]
Equivalently, one may treat the pair similarity \(s_{ij}\) as a binary-classification score and use logistic loss
\[
L_{\text{bin}}(i,j)
=
-\Bigl[
y_{ij}\log s_{ij}
+
(1-y_{ij})\log(1-s_{ij})
\Bigr].
\]

The goal is: **positive pairs are pulled together**, while **negative pairs are pushed apart by at least a margin \(m\)**. The margin prevents the embedding from wasting capacity on already well-separated negative pairs.

### Triplet loss

A **triplet loss** uses three samples:
\[
(a,p,n),
\]
where \(a\) is the anchor, \(p\) is a positive sample similar to \(a\), and \(n\) is a negative sample dissimilar to \(a\). The standard triplet loss is
\[
L_{\text{triplet}}(a,p,n)
=
\max\!\Bigl(
0,\;
\|f(a)-f(p)\|^2
-
\|f(a)-f(n)\|^2
+
m
\Bigr),
\]
where \(m>0\) is a margin.

It enforces the ordering
\[
\|f(a)-f(p)\|^2 + m
\;\le\;
\|f(a)-f(n)\|^2,
\]
i.e. the anchor should be closer to the positive than to the negative by at least the margin \(m\). If this condition is already satisfied, the loss is zero; otherwise, the embedding is updated to pull \(a\) toward \(p\) and push \(a\) away from \(n\).

In short:

- **Binary loss:** pairwise supervision; pull similar pairs together and push dissimilar pairs apart beyond a margin.
- **Triplet loss:** relative three-way supervision; ensure an anchor is closer to its positive than to its negative by a margin.
