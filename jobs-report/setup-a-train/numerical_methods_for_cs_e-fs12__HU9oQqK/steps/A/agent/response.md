

The elements of $\mathbf{A}$ are defined by $A_{ij} = f\left( \frac{i+j}{n} \right)$ for $i, j \in \{1, 2, \dots, n\}$. 

Observe that the value of each entry $A_{ij}$ depends solely on the sum $s = i+j$. Since $i$ and $j$ are independent and each ranges over $\{1, 2, \dots, n\}$, the sum $s$ takes all possible integer values from $1+1=2$ to $n+n=2n$. 

Thus, the set of possible values for $s$ is $\{2, 3, \dots, 2n\}$. The number of distinct integers in this set is:
$$ (2n) - 2 + 1 = 2n - 1. $$

Consequently, the argument of the function $f$, namely $\frac{i+j}{n}$, can only take values from the set $\left\{ \frac{2}{n}, \frac{3}{n}, \dots, \frac{2n}{n} \right\}$, which also contains exactly $2n - 1$ distinct real numbers. 

Because $f: \mathbb{R} \rightarrow \mathbb{R}$ is an arbitrary function, we are free to choose $f$ such that it maps each element of this finite set to a distinct real number (e.g., $f(x) = x$). In such a case, every distinct value of the argument yields a distinct numerical value for the matrix entries.

Therefore, the elements of $\mathbf{A}$ can attain at most $\boxed{2n - 1}$ different numerical values.