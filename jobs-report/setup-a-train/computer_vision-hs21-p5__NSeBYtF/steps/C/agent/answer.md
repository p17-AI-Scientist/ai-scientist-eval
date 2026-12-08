## Question C: First iteration of \(k\)-means with \(k=2\)

The data points are
\[
P_1=(3,1),\quad P_2=(3,2),\quad P_3=(4,1),\quad P_4=(4,2),\quad P_5=(1,3),\quad P_6=(1,4).
\]
The initial centroids are
\[
\mathbf{c}_1^{(0)}=(0,4),\qquad \mathbf{c}_2^{(0)}=(3,3).
\]

For assignment, use squared Euclidean distance
\[
d^2(\mathbf{x},\mathbf{c}) = \|\mathbf{x}-\mathbf{c}\|_2^2.
\]
Using squared Euclidean distance gives the same nearest-centroid assignment as Euclidean distance.

### 1. Assignment step

Compute for each point its squared distance to each centroid:

\[
\begin{array}{c|c|c|c}
\text{Point} & d^2(P_i,\mathbf{c}_1^{(0)}) & d^2(P_i,\mathbf{c}_2^{(0)}) & \text{Assigned cluster} \\
\hline
(3,1) & (3-0)^2+(1-4)^2=9+9=18 & (3-3)^2+(1-3)^2=0+4=4 & 2 \\
(3,2) & (3-0)^2+(2-4)^2=9+4=13 & (3-3)^2+(2-3)^2=0+1=1 & 2 \\
(4,1) & (4-0)^2+(1-4)^2=16+9=25 & (4-3)^2+(1-3)^2=1+4=5 & 2 \\
(4,2) & (4-0)^2+(2-4)^2=16+4=20 & (4-3)^2+(2-3)^2=1+1=2 & 2 \\
(1,3) & (1-0)^2+(3-4)^2=1+1=2 & (1-3)^2+(3-3)^2=4+0=4 & 1 \\
(1,4) & (1-0)^2+(4-4)^2=1+0=1 & (1-3)^2+(4-3)^2=4+1=5 & 1
\end{array}
\]

Thus, after the assignment step,
\[
C_1 = \{(1,3),(1,4)\},
\]
\[
C_2 = \{(3,1),(3,2),(4,1),(4,2)\}.
\]

There are no ties: each point has a unique nearest centroid.

### 2. Update step

Recompute each centroid as the mean of the points assigned to its cluster.

For cluster \(1\):
\[
\mathbf{c}_1^{(1)}
=
\frac{(1,3)+(1,4)}{2}
=
\left(\frac{1+1}{2},\frac{3+4}{2}\right)
=
(1,3.5).
\]

For cluster \(2\):
\[
\mathbf{c}_2^{(1)}
=
\frac{(3,1)+(3,2)+(4,1)+(4,2)}{4}
=
\left(\frac{3+3+4+4}{4},\frac{1+2+1+2}{4}\right)
=
\left(\frac{14}{4},\frac{6}{4}\right)
=
(3.5,1.5).
\]

### Result of the first iteration

After the first iteration, the cluster assignments are
\[
C_1=\{(1,3),(1,4)\},\qquad
C_2=\{(3,1),(3,2),(4,1),(4,2)\},
\]
and the updated centroids are
\[
\mathbf{c}_1^{(1)}=(1,3.5),\qquad
\mathbf{c}_2^{(1)}=(3.5,1.5).
\]

The next iteration would reassign points using these new centroids.
