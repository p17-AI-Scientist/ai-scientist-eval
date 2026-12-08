The max pooling operation uses a \(2 \times 2\) kernel with stride \(2\) and no padding. Since the input is \(4 \times 4\), the kernel partitions the image into four non-overlapping \(2 \times 2\) regions. For each region, the output is the maximum value inside it.

The four regions and their maxima are:

\[
\begin{bmatrix}
1 & 5\\
9 & 0
\end{bmatrix}
\longrightarrow \max(1,5,9,0)=9
\]

\[
\begin{bmatrix}
3 & 2\\
1 & 4
\end{bmatrix}
\longrightarrow \max(3,2,1,4)=4
\]

\[
\begin{bmatrix}
5 & 1\\
3 & 4
\end{bmatrix}
\longrightarrow \max(5,1,3,4)=5
\]

\[
\begin{bmatrix}
7 & 3\\
3 & 2
\end{bmatrix}
\longrightarrow \max(7,3,3,2)=7
\]

Therefore, the output of the max pooling layer is the \(2 \times 2\) matrix

\[
\boxed{
\begin{bmatrix}
9 & 4\\
5 & 7
\end{bmatrix}
}
\]

So the result is

\[
\boxed{[[9,4],[5,7]]}
\]

or in matrix form:

\[
\boxed{
\begin{bmatrix}
9 & 4\\
5 & 7
\end{bmatrix}
}
\]
