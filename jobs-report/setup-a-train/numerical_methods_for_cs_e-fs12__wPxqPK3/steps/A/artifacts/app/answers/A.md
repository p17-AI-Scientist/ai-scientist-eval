The element in row \(i\), column \(j\) is

\[
A_{ij}=f\left(\frac{i+j}{n}\right).
\]

Its numerical value depends only on the sum \(i+j\). Since \(1\le i,j\le n\),

\[
2 \le i+j \le 2n.
\]

Thus \(i+j\) can take exactly the \(2n-1\) integer values

\[
2,3,\dots,2n.
\]

Therefore the elements of \(\mathbf A\) can attain at most \(2n-1\) different numerical values. This bound is attainable, for example when \(f\) is injective on the finite set \(\left\{\frac{k}{n}: k=2,\dots,2n\right\}\). In that case, distinct values of \(i+j\) give distinct values of \(f((i+j)/n)\).

\[
\boxed{2n-1}
\]

So the maximum possible number of different numerical values among the elements of \(\mathbf A\) is \(\boxed{2n-1}\).
