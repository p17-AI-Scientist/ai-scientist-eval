# Answer C

A max pooling layer with kernel size \(2\times 2\) and stride \(2\) partitions the \(4\times4\) input image into non-overlapping \(2\times2\) blocks. With no padding, this gives exactly four pooling windows:

\[
I=
\begin{bmatrix}
1 & 5 & 3 & 2 \\
9 & 0 & 1 & 4 \\
5 & 1 & 7 & 3 \\
3 & 4 & 3 & 2
\end{bmatrix}.
\]

The four \(2\times2\) windows are:

\[
\begin{bmatrix}
1 & 5\\
9 & 0
\end{bmatrix},
\quad
\begin{bmatrix}
3 & 2\\
1 & 4
\end{bmatrix},
\quad
\begin{bmatrix}
5 & 1\\
3 & 4
\end{bmatrix},
\quad
\begin{bmatrix}
7 & 3\\
3 & 2
\end{bmatrix}.
\]

Taking the maximum in each window:

\[
\max\{1,5,9,0\}=9,
\]

\[
\max\{3,2,1,4\}=4,
\]

\[
\max\{5,1,3,4\}=5,
\]

\[
\max\{7,3,3,2\}=7.
\]

Therefore, the output of the max pooling layer is the \(2\times2\) matrix

\[
\boxed{
\begin{bmatrix}
9 & 4\\
5 & 7
\end{bmatrix}
}
\]

or equivalently,

\[
\boxed{
\begin{bmatrix}
9 & 4 \\
5 & 7
\end{bmatrix}
}.
\]

In row-major order, this is \((9,4,5,7)\).
