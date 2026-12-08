

# Solution to Question A

## Line $L_1$

The parametric equations for line $L_1$ are given by:
$$
\begin{cases}
x = 5m + 4 \\
y = 2m + 2
\end{cases}
$$

To find the implicit line equation in the form $ax + by + c = 0$, we must eliminate the parameter $m$.

From the first equation, we solve for $m$:
$$ m = \frac{x - 4}{5} $$

Substitute this expression into the second equation for $y$:
$$ y = 2\left(\frac{x - 4}{5}\right) + 2 $$

Multiply the entire equation by 5 to clear the fraction:
$$ 5y = 2(x - 4) + 10 $$

Expand and simplify:
$$ 5y = 2x - 8 + 10 $$
$$ 5y = 2x + 2 $$

Rearrange the terms so that the right-hand side is 0:
$$ 2x - 5y + 2 = 0 $$

Thus, the line equation associated with $L_1$ is **$2x - 5y + 2 = 0$**.

The homogeneous representation of a line $ax + by + c = 0$ is the column vector $l = [a, b, c]^T$. Therefore, the homogeneous representation $l_1$ is:
$$ l_1 = \begin{bmatrix} 2 \\ -5 \\ 2 \end{bmatrix} $$

## Line $L_2$

The parametric equations for line $L_2$ are given by:
$$
\begin{cases}
x = 3m - 1 \\
y = -m + 2
\end{cases}
$$

Similarly, we eliminate the parameter $m$.
From the first equation, we solve for $m$:
$$ m = \frac{x + 1}{3} $$

Substitute this into the equation for $y$:
$$ y = -\left(\frac{x + 1}{3}\right) + 2 $$

Multiply the entire equation by 3:
$$ 3y = -(x + 1) + 6 $$
$$ 3y = -x - 1 + 6 $$
$$ 3y = -x + 5 $$

Rearrange the terms so that the right-hand side is 0:
$$ x + 3y - 5 = 0 $$

Thus, the line equation associated with $L_2$ is **$x + 3y - 5 = 0$**.

The homogeneous representation $l_2$ associated with $L_2$ is:
$$ l_2 = \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix} $$