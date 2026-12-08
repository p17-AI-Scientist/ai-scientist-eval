## Question C — First iteration of \(K\)-means with \(k=2\)

Let the six points be

\[
\begin{aligned}
x_1&=(3,1), & x_2&=(3,2), & x_3&=(4,1),\\
x_4&=(4,2), & x_5&=(1,3), & x_6&=(1,4).
\end{aligned}
\]

The two initial centroids are

\[
c_1^{(0)}=(0,4), \qquad c_2^{(0)}=(3,3).
\]

For \(K\)-means, each point is assigned to the nearest centroid in Euclidean distance. It is sufficient to compare squared Euclidean distances, since the square root is monotone.

### 1. Assignment step

Compute for each point \(x_i\):

\[
d^2(x_i,c_1^{(0)}) = \|x_i-(0,4)\|^2,\qquad
d^2(x_i,c_2^{(0)}) = \|x_i-(3,3)\|^2.
\]

| Point | \(d^2\) to \(c_1^{(0)}=(0,4)\) | \(d^2\) to \(c_2^{(0)}=(3,3)\) | Assigned to |
|---|---:|---:|---|
| \((3,1)\) | \(3^2+(-3)^2=18\) | \(0^2+(-2)^2=4\) | \(c_2\) |
| \((3,2)\) | \(3^2+(-2)^2=13\) | \(0^2+(-1)^2=1\) | \(c_2\) |
| \((4,1)\) | \(4^2+(-3)^2=25\) | \(1^2+(-2)^2=5\) | \(c_2\) |
| \((4,2)\) | \(4^2+(-2)^2=20\) | \(1^2+(-1)^2=2\) | \(c_2\) |
| \((1,3)\) | \(1^2+(-1)^2=2\) | \((-2)^2+0^2=4\) | \(c_1\) |
| \((1,4)\) | \(1^2+0^2=1\) | \((-2)^2+1^2=5\) | \(c_1\) |

Thus after the assignment step the clusters are

\[
C_1^{(1)}=\{(1,3),(1,4)\},
\qquad
C_2^{(1)}=\{(3,1),(3,2),(4,1),(4,2)\}.
\]

### 2. Update step

Recompute each centroid as the mean of the points assigned to its cluster:

\[
c_1^{(1)}
=
\frac{(1,3)+(1,4)}{2}
=
\left(\frac{1+1}{2},\frac{3+4}{2}\right)
=
(1,3.5),
\]

\[
c_2^{(1)}
=
\frac{(3,1)+(3,2)+(4,1)+(4,2)}{4}
=
\left(\frac{3+3+4+4}{4},\frac{1+2+1+2}{4}\right)
=
\left(\frac{14}{4},\frac{6}{4}\right)
=
(3.5,1.5).
\]

Therefore, after the first iteration of \(K\)-means:

\[
\boxed{
C_1^{(1)}=\{(1,3),(1,4)\},\qquad c_1^{(1)}=(1,3.5),
}
\]

\[
\boxed{
C_2^{(1)}=\{(3,1),(3,2),(4,1),(4,2)\},\qquad c_2^{(1)}=(3.5,1.5).
}
\]

The algorithm would continue by reassigning points using these updated centroids until the assignments no longer change (or another stopping criterion is met).
