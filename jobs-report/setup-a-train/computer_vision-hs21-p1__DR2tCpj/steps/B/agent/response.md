

### Homogeneous Representation of a 2D Point
Given a 2D Cartesian point $(x, y)$, one possible homogeneous representation $p$ is obtained by appending a coordinate of $1$:
$$ p = \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} $$
(Note: Homogeneous coordinates are defined up to a non-zero scale factor $w$, so $p = [wx, wy, w]^\top$ for any $w \neq 0$ is equally valid.)

### Condition for a Point to Lie on a Line
Given a 2D line in homogeneous representation $l = [a, b, c]^\top$ corresponding to the implicit equation $ax + by + c = 0$, a point in homogeneous representation $p$ lies on the line if and only if their dot product vanishes:
$$ l^\top p = 0 $$
Substituting $p = [x, y, 1]^\top$ and $l = [a, b, c]^\top$ yields $ax + by + c = 0$, which is exactly the condition for the point to lie on the line.

### Checking if $(6.5, 3)$ lies on $L_1$
From Question A, the implicit equation for $L_1$ is $2x - 5y + 2 = 0$. Substituting $(x, y) = (6.5, 3)$:
$$ 2(6.5) - 5(3) + 2 = 13 - 15 + 2 = 0 $$
The equation is satisfied, so the point **does lie** on $L_1$.

*(Verification via parametric form: $x = 5m + 4 \implies 6.5 = 5m + 4 \implies m = 0.5$. Plugging $m = 0.5$ into $y = 2m + 2$ gives $y = 2(0.5) + 2 = 3$, which matches the given point.)*

### Checking if $(-2, 5)$ lies on $L_2$
From Question A, the implicit equation for $L_2$ is $x + 3y - 5 = 0$. Substituting $(x, y) = (-2, 5)$:
$$ (-2) + 3(5) - 5 = -2 + 15 - 5 = 8 \neq 0 $$
The equation is not satisfied, so the point **does not lie** on $L_2$.

*(Verification via parametric form: $y = -m + 2 \implies 5 = -m + 2 \implies m = -3$. Plugging $m = -3$ into $x = 3m - 1$ gives $x = 3(-3) - 1 = -10 \neq -2$, confirming the point is not on the line.)*