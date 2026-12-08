## Binary loss

A **binary loss** for similarity learning is defined on a **pair** of samples \((x_i,x_j)\) with a binary label
\[
y_{ij}=
\begin{cases}
1, & x_i \text{ and } x_j \text{ are similar},\\
0, & x_i \text{ and } x_j \text{ are dissimilar}.
\end{cases}
\]
We learn an embedding \(f(\cdot)\) and define a distance, e.g.
\[
d_{ij}=\|f(x_i)-f(x_j)\|_2.
\]
The binary loss penalizes the network when similar pairs are far apart or dissimilar pairs are close. A common form is the **contrastive loss**
\[
L_{\text{bin}}(i,j)
=
y_{ij}\,d_{ij}^2
+
(1-y_{ij})\,\max(0,m-d_{ij})^2,
\]
where \(m>0\) is a margin. Thus:
- if \(y_{ij}=1\), the loss is \(d_{ij}^2\), pulling similar embeddings together;
- if \(y_{ij}=0\), the loss is \(\max(0,m-d_{ij})^2\), pushing dissimilar embeddings at least distance \(m\) apart.

Equivalently, one may treat the pair as a binary classification problem, e.g. using a logistic loss on a similarity score \(s_{ij}\):
\[
L_{\text{bin}}(i,j)
=
-y_{ij}\log \sigma(s_{ij})
-(1-y_{ij})\log\bigl(1-\sigma(s_{ij})\bigr).
\]
In all cases, the binary loss supervises **absolute pairwise similarity**: same-class pairs should be close, different-class pairs should be far.

## Triplet loss

A **triplet loss** is defined on a triplet
\[
(x_a,x_p,x_n),
\]
where \(x_a\) is the **anchor**, \(x_p\) is a **positive** sample of the same identity/class as the anchor, and \(x_n\) is a **negative** sample of a different identity/class. With embedding \(f\) and distance \(d(u,v)=\|f(u)-f(v)\|_2\), the standard triplet loss is
\[
L_{\text{tri}}(a,p,n)
=
\max\left(0,\; d(a,p)-d(a,n)+m\right),
\]
where \(m>0\) is a margin. Some variants use squared distances:
\[
L_{\text{tri}}
=
\max\left(0,\; \|f(x_a)-f(x_p)\|_2^2
-\|f(x_a)-f(x_n)\|_2^2+m\right).
\]
The loss is zero when
\[
d(a,p)+m \le d(a,n),
\]
i.e. when the positive is closer to the anchor than the negative by at least the margin \(m\). Otherwise, it penalizes the violation.

In contrast to the binary loss, the triplet loss supervises **relative ordering**: it does not require an absolute distance threshold, but requires the anchor to be closer to positives than to negatives. It is often more effective for fine-grained similarity learning because it directly enforces discrimination between similar and dissimilar examples.
