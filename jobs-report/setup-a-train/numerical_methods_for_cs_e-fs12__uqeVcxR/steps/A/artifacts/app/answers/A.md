For entries \(A_{ij}\), the argument of \(f\) is
\[
\frac{i+j}{n}.
\]
Since \(1\le i,j\le n\), the integer sum \(i+j\) can take exactly the values
\[
2,3,\dots,2n,
\]
so there are \(2n-1\) possible arguments \(\frac{i+j}{n}\). Therefore, regardless of the function \(f\), the matrix \(A\) can contain at most \(2n-1\) different numerical values.

This bound is attainable: choose, for example, \(f(x)=x\), which is injective on these arguments. Then distinct values of \(i+j\) produce distinct entries \(\frac{i+j}{n}\).

Hence the maximum possible number of different numerical values is
\[
\boxed{2n-1}.
\]
