

# Answer to A1

To find the third Taylor polynomial of the function $f(x, y) = e^{\sin(x) + y^2}$ at the point $(0, 0)$, we can use the method of composing known Taylor series expansions. This approach is rigorous and avoids the extensive calculation of partial derivatives.

### 1. Expansion of the inner function
Let $u(x, y) = \sin(x) + y^2$. We use the Maclaurin series expansion for $\sin(x)$:
$$ \sin(x) = x - \frac{x^3}{6} + O(x^5) $$
Thus, the expansion of $u(x, y)$ near $(0, 0)$, keeping terms up to degree 3, is:
$$ u(x, y) = x - \frac{x^3}{6} + y^2 + O(\|(x, y)\|^4) $$

### 2. Expansion of the outer function
The Maclaurin series expansion for $e^z$ is:
$$ e^z = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + O(z^4) $$
Substituting $z = u(x, y)$ into this series gives:
$$ f(x, y) = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + O(u^4) $$

### 3. Substitution and simplification
We substitute the expression for $u(x, y)$ into the expansion for $e^z$ and collect terms up to total degree 3. Note that any term with total degree $> 3$ is absorbed into the error term $O(\|(x, y)\|^4)$.

*   **Linear and cubic terms from $u$:**
    $$ u = x + y^2 - \frac{1}{6}x^3 + O(4) $$

*   **Quadratic terms from $\frac{1}{2}u^2$:**
    $$ \frac{1}{2}u^2 = \frac{1}{2}\left(x + y^2 - \frac{x^3}{6} + \dots\right)^2 $$
    Expanding the square and keeping only terms of degree $\le 3$:
    $$ \frac{1}{2}\left(x^2 + 2xy^2 + y^4 + \dots\right) = \frac{1}{2}x^2 + xy^2 + O(4) $$
    (Note: $y^4$ is of degree 4, and cross-terms involving $x^3$ are of degree $\ge 4$).

*   **Cubic terms from $\frac{1}{6}u^3$:**
    $$ \frac{1}{6}u^3 = \frac{1}{6}\left(x + y^2 - \dots\right)^3 $$
    Expanding the cube and keeping only terms of degree $\le 3$:
    $$ \frac{1}{6}\left(x^3 + \dots\right) = \frac{1}{6}x^3 + O(4) $$

### 4. Final Combination
Summing the contributions from each part:
$$ f(x, y) \approx 1 + \left(x + y^2 - \frac{1}{6}x^3\right) + \left(\frac{1}{2}x^2 + xy^2\right) + \frac{1}{6}x^3 $$

Grouping by degree:
*   Degree 0: $1$
*   Degree 1: $x$
*   Degree 2: $\frac{1}{2}x^2 + y^2$
*   Degree 3: $-\frac{1}{6}x^3 + xy^2 + \frac{1}{6}x^3 = xy^2$

The cubic terms $-\frac{1}{6}x^3$ and $+\frac{1}{6}x^3$ cancel out exactly.

Thus, the third Taylor polynomial of $f$ at $(0, 0)$ is:
$$ T_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2 $$