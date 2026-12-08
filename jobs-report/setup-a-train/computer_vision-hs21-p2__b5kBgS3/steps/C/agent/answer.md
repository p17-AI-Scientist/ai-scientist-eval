# Question C

The input image is

\[
I =
\begin{bmatrix}
1 & 5 & 3 & 2\\
9 & 0 & 1 & 4\\
5 & 1 & 7 & 3\\
3 & 4 & 3 & 2
\end{bmatrix}.
\]

A max pooling layer with kernel size \(2 \times 2\), stride \(2\), and no padding partitions the \(4 \times 4\) image into non-overlapping \(2 \times 2\) blocks and takes the maximum value in each block.

The four blocks are:

\[
\begin{bmatrix}
1 & 5\\
9 & 0
\end{bmatrix},
\qquad
\begin{bmatrix}
3 & 2\\
1 & 4
\end{bmatrix},
\]

\[
\begin{bmatrix}
5 & 1\\
3 & 4
\end{bmatrix},
\qquad
\begin{bmatrix}
7 & 3\\
3 & 2
\end{bmatrix}.
\]

Taking the maximum of each block:

\[
\max\{1,5,9,0\} = 9,
\]
\[
\max\{3,2,1,4\} = 4,
\]
\[
\max\{5,1,3,4\} = 5,
\]
\[
\max\{7,3,3,2\} = 7.
\]

Therefore, the output of the max pooling layer is

\[
\boxed{
\begin{bmatrix}
9 & 4\\
5 & 7
\end{bmatrix}
}
\]

which is a \(2 \times 2\) output.
