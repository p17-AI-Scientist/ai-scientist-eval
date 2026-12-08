# First K-means iteration (\(k=2\))

The six points are

\[
P_1=(3,1),\quad P_2=(3,2),\quad P_3=(4,1),\quad P_4=(4,2),\quad P_5=(1,3),\quad P_6=(1,4).
\]

The initial centroids are

\[
c_1^{(0)}=(0,4),\qquad c_2^{(0)}=(3,3).
\]

For assignment, it is equivalent to compare squared Euclidean distances

\[
\|P_i-c_j\|_2^2=(x_i-x_j)^2+(y_i-y_j)^2.
\]

## 1. Assignment step

Compute the squared distance of each point to both centroids:

| Point | To \(c_1=(0,4)\) | To \(c_2=(3,3)\) | Assigned cluster |
|---|---:|---:|---|
| \((3,1)\) | \((3-0)^2+(1-4)^2=18\) | \((3-3)^2+(1-3)^2=4\) | \(C_2\) |
| \((3,2)\) | \((3-0)^2+(2-4)^2=13\) | \((3-3)^2+(2-3)^2=1\) | \(C_2\) |
| \((4,1)\) | \((4-0)^2+(1-4)^2=25\) | \((4-3)^2+(1-3)^2=5\) | \(C_2\) |
| \((4,2)\) | \((4-0)^2+(2-4)^2=20\) | \((4-3)^2+(2-3)^2=2\) | \(C_2\) |
| \((1,3)\) | \((1-0)^2+(3-4)^2=2\) | \((1-3)^2+(3-3)^2=4\) | \(C_1\) |
| \((1,4)\) | \((1-0)^2+(4-4)^2=1\) | \((1-3)^2+(4-3)^2=5\) | \(C_1\) |

Thus the clusters after the first assignment are

\[
C_1=\{(1,3),(1,4)\},
\]

\[
C_2=\{(3,1),(3,2),(4,1),(4,2)\}.
\]

## 2. Update step

Recompute each centroid as the mean of the points in its cluster.

For \(C_1\):

\[
c_1^{(1)}
=
\frac{(1,3)+(1,4)}{2}
=
\left(\frac{1+1}{2},\frac{3+4}{2}\right)
=
(1,3.5).
\]

For \(C_2\):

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

Therefore, after the first iteration the centroids are

\[
\boxed{c_1^{(1)}=(1,3.5)},\qquad
\boxed{c_2^{(1)}=(3.5,1.5)}.
\]

In summary, the first iteration assigns \((1,3)\) and \((1,4)\) to the first cluster, and all remaining four points to the second cluster, then updates the centroids to \((1,3.5)\) and \((3.5,1.5)\).
