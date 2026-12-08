

The elements of the matrix $\mathbf{A}$ are given by
$$A_{i,j} = f\left( \frac{i+j}{n} \right), \quad 1 \le i, j \le n.$$
The value of each element $A_{i,j}$ depends entirely on the sum of the indices $s = i+j$. 

Since $i$ and $j$ are integers satisfying $1 \le i \le n$ and $1 \le j \le n$, the sum $s = i+j$ ranges from a minimum of $1+1=2$ to a maximum of $n+n=2n$. Because $i$ and $j$ can be chosen independently, $s$ takes on every integer value in the interval $[2, 2n]$. 

The set of distinct values that $s$ can take is $\{2, 3, \dots, 2n\}$. The number of distinct integers in this set is:
$$2n - 2 + 1 = 2n - 1.$$
Consequently, the argument of the function $f$, which is $\frac{i+j}{n}$, takes at most $2n-1$ distinct values:
$$\left\{ \frac{2}{n}, \frac{3}{n}, \dots, \frac{2n}{n} \right\}.$$

Since $f: \mathbb{R} \rightarrow \mathbb{R}$ is an arbitrary function, it is possible to choose $f$ such that it maps each of these $2n-1$ distinct arguments to a distinct real number (for instance, $f(x) = x$). In this case, every distinct anti-diagonal of $\mathbf{A}$ (where $i+j$ is constant) will hold a unique value. 

Therefore, the elements of $\mathbf{A}$ can attain at most **$2n-1$** different numerical values.