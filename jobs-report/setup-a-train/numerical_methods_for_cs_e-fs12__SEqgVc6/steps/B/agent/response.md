

**Answer to Question B**

A matrix $\mathbf{T} \in \mathbb{R}^{n,n}$ is a Toeplitz matrix if its entries depend only on the difference between the row and column indices, i.e., $T_{i,j} = t_{i-j}$ for some scalar sequence $(t_k)_{k=-(n-1)}^{n-1}$.

The given matrix $\mathbf{A}$ has entries $A_{i,j} = f\left(\frac{i+j}{n}\right)$. Since the entries depend on the sum $i+j$, $\mathbf{A}$ is a Hankel matrix. To transform a Hankel matrix into a Toeplitz matrix, we need to permute the rows (or columns) such that the sum $i+j$ in the argument of $f$ is converted into a difference.

Consider the permutation matrix $\mathbf{P}$ that reverses the order of the rows. Its entries are given by:
$$ \mathbf{P}_{i,j} = \begin{cases} 1 & \text{if } j = n+1-i, \\ 0 & \text{otherwise.} \end{cases} $$
This is the exchange matrix (or anti-identity matrix), which has $1$s on the anti-diagonal and $0$s elsewhere.

Let $\mathbf{B} = \mathbf{P}\mathbf{A}$. Using the definition of matrix multiplication, the entries of $\mathbf{B}$ are:
$$ B_{i,j} = \sum_{k=1}^n \mathbf{P}_{i,k} A_{k,j}. $$
Because $\mathbf{P}_{i,k} = 1$ if and only if $k = n+1-i$ (and $0$ otherwise), the sum collapses to a single term:
$$ B_{i,j} = A_{n+1-i, j}. $$
Substituting the explicit formula for $\mathbf{A}$:
$$ B_{i,j} = f\left(\frac{(n+1-i) + j}{n}\right) = f\left(\frac{n+1 - (i-j)}{n}\right) = f\left(1 + \frac{1}{n} - \frac{i-j}{n}\right). $$
This expression depends exclusively on the difference $i-j$. By defining a function $g(k) = f\left(1 + \frac{1-k}{n}\right)$, we can write $B_{i,j} = g(i-j)$. 

Since $B_{i,j}$ is a function of $i-j$ alone, $\mathbf{B} = \mathbf{P}\mathbf{A}$ is a Toeplitz matrix by definition. 

Thus, the required permutation matrix is the $n \times n$ exchange matrix $\mathbf{P}$ with $1$s on the anti-diagonal and $0$s elsewhere. $\blacksquare$