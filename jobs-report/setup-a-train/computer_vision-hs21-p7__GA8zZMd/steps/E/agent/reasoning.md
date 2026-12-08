The user wants to compute the residual of the Fundamental Matrix constraint for the given correspondence $(\mathbf{x}_1, \mathbf{x}_2)$.
The points are $\mathbf{x}_1 = (400, 200)^\top$ and $\mathbf{x}_2 = (480, 260)^\top$.
The hint says "You don't need to explicitly assemble the Fundamental Matrix." This suggests using the relationship $F = K^{-\top} E K^{-1}$.
The constraint is $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$.
Let $\mathbf{u}_1$ and $\mathbf{u}_2$ be the homogeneous pixel coordinates.
$\mathbf{u}_1 = (400, 200, 1)^\top$, $\mathbf{u}_2 = (480, 260, 1)^\top$.
The residual is $r = \mathbf{u}_2^\top F \mathbf{u}_1$.
Substitute $F = K^{-\top} E K^{-1}$:
$r = \mathbf{u}_2^\top K^{-\top} E K^{-1} \mathbf{u}_1$.
Let $\mathbf{x}_1' = K^{-1} \mathbf{u}_1$ and $\mathbf{x}_2' = K^{-1} \mathbf{u}_2$ be the normalized coordinates.
Then $r = (\mathbf{x}_2')^\top E \mathbf{x}_1'$.
So I just need to normalize the pixel coordinates and compute the dot product with the Essential Matrix $E$ computed in Question A.

Step 1: Normalize the pixel coordinates.
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.
Inverse of $K$:
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$.

For $\mathbf{u}_1 = (400, 200, 1)^\top$:
$\mathbf{x}_1' = K^{-1} \mathbf{u}_1 = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 - 2 \\ 1 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$.

For $\mathbf{u}_2 = (480, 260, 1)^\top$:
$\mathbf{x}_2' = K^{-1} \mathbf{u}_2 = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 480 \\ 260 \\ 1 \end{bmatrix} = \begin{bmatrix} 2.4 - 2 \\ 1.3 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}$.

Step 2: Compute the residual $r = (\mathbf{x}_2')^\top E \mathbf{x}_1'$.
From Question A, $E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.

First compute $E \mathbf{x}_1'$:
$E \mathbf{x}_1' = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 1(0) + 2(-0.5) + 0(1) \\ 2(0) + 0(-0.5) - 2(1) \\ 0(0) + 2(-0.5) + 1(1) \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.

Now compute $(\mathbf{x}_2')^\top (E \mathbf{x}_1')$:
$r = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix} = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 + 0 = 0$.

So the residual is 0.

Let me double check the calculations.
$K^{-1} \mathbf{u}_1$:
$x_1 = (400-400)/200 = 0$.
$y_1 = (200-300)/200 = -100/200 = -0.5$.
$z_1 = 1$.
Correct.

$K^{-1} \mathbf{u}_2$:
$x_2 = (480-400)/200 = 80/200 = 0.4$.
$y_2 = (260-300)/200 = -40/200 = -0.2$.
$z_2 = 1$.
Correct.

$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
$E \mathbf{x}_1' = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.
$1(0) + 2(-0.5) + 0 = -1$.
$2(0) + 0(-0.5) - 2(1) = -2$.
$0(0) + 2(-0.5) + 1(1) = 0$.
Correct.

$(\mathbf{x}_2')^\top (-1, -2, 0)^\top = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$.
Correct.

The residual is 0.

Wait, the problem says "Compute the residual of the Fundamental Matrix constraint for the correspondence".
Usually residual means the value of the equation. So $r = \mathbf{x}_2^\top F \mathbf{x}_1$.
It is 0.

Is there any ambiguity? "Compute the residual" could mean the vector $(\mathbf{x}_2^\top F \mathbf{x}_1)$.
Or it could mean the epipolar line $l_2 = F \mathbf{x}_1$ and the distance of $\mathbf{x}_2$ to $l_2$.
But "residual of the constraint" usually refers to the scalar value satisfying the constraint.
The hint "You don't need to explicitly assemble the Fundamental Matrix" strongly implies computing $\mathbf{x}_2^\top F \mathbf{x}_1$ via normalized coordinates.

Let's write down the solution clearly.

1. Define the homogeneous coordinates $\mathbf{u}_1 = (400, 200, 1)^\top$ and $\mathbf{u}_2 = (480, 260, 1)^\top$.
2. The constraint is $\mathbf{u}_2^\top F \mathbf{u}_1$.
3. Use $F = K^{-\top} E K^{-1}$.
4. The constraint becomes $\mathbf{u}_2^\top K^{-\top} E K^{-1} \mathbf{u}_1 = (K^{-1}\mathbf{u}_2)^\top E (K^{-1}\mathbf{u}_1)$.
5. Let $\mathbf{x}_1 = K^{-1}\mathbf{u}_1$ and $\mathbf{x}_2 = K^{-1}\mathbf{u}_2$.
6. Compute $\mathbf{x}_1$ and $\mathbf{x}_2$.
7. Compute $\mathbf{x}_2^\top E \mathbf{x}_1$.
8. State the result.

Calculations:
$K^{-1} = \begin{bmatrix} 0.005 & 0 & -2 \\ 0 & 0.005 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$.
$\mathbf{x}_1 = \begin{bmatrix} 0.005(400) - 2 \\ 0.005(200) - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$.
$\mathbf{x}_2 = \begin{bmatrix} 0.005(480) - 2 \\ 0.005(260) - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}$.

$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.

$E \mathbf{x}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.

$\mathbf{x}_2^\top (E \mathbf{x}_1) = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$.

The residual is 0.

Wait, check the problem statement again.
"The images contain two corresponding keypoints $\mathbf{x}_1 = (400, 200)^\top$ (in $I_1$) and $\mathbf{x}_2 = (480, 260)^\top$ (in $I_2$)."
Usually $(x, y)$ corresponds to column, row in image coordinates.
Image size is $w=800, h=600$.
Principal point is $(400, 300)$.
So $x$ is horizontal (col), $y$ is vertical (row).
My calculations assumed standard computer vision notation where $x$ is horizontal and $y$ is vertical.
$K = \begin{bmatrix} f & 0 & c_x \\ 0 & f & c_y \\ 0 & 0 & 1 \end{bmatrix}$.
$f=200, c_x=400, c_y=300$.
$\mathbf{u}_1 = (400, 200, 1)^\top$.
$x=400, y=200$.
$\mathbf{x}_1 = K^{-1} \mathbf{u}_1$.
$x_{norm} = (x - c_x) / f = (400 - 400) / 200 = 0$.
$y_{norm} = (y - c_y) / f = (200 - 300) / 200 = -0.5$.
So $\mathbf{x}_1 = (0, -0.5, 1)^\top$.
$\mathbf{u}_2 = (480, 260, 1)^\top$.
$x=480, y=260$.
$x_{norm} = (480 - 400) / 200 = 0.4$.
$y_{norm} = (260 - 300) / 200 = -0.2$.
So $\mathbf{x}_2 = (0.4, -0.2, 1)^\top$.
This matches my previous calculation.

The residual is exactly 0. This makes sense if the keypoints are "perfect correspondences" as hinted in Question A ("for a perfect correspondence"). Although Question A says "for a perfect correspondence ($\hat{\mathbf{x}}_1$, $\hat{\mathbf{x}}_2$)", implying $\mathbf{x}_1$ and $\mathbf{x}_2$ might be the perfect ones given in the problem context. The problem context says "The images contain two corresponding keypoints...". It doesn't explicitly say they are perfect, but usually in these problems, the given points are the ones that satisfy the geometry unless specified otherwise (e.g. "with noise"). Given the exact integer coordinates and the result being exactly 0, it's highly likely they are perfect correspondences.

So the residual is 0.

Structure of the answer:
1. Define the homogeneous coordinates for the keypoints.
2. State the fundamental matrix constraint $\mathbf{u}_2^\top F \mathbf{u}_1 = 0$.
3. Use the relation $F = K^{-\top} E K^{-1}$ to transform the constraint to normalized coordinates: $\mathbf{x}_2^\top E \mathbf{x}_1 = 0$, where $\mathbf{x} = K^{-1} \mathbf{u}$.
4. Calculate $\mathbf{x}_1$ and $\mathbf{x}_2$.
5. Calculate the residual $r = \mathbf{x}_2^\top E \mathbf{x}_1$ using the $E$ from Question A.
6. Conclude the value is 0.

Just to be absolutely sure about the matrix multiplication order.
$\mathbf{u}_2^\top F \mathbf{u}_1 = \mathbf{u}_2^\top K^{-\top} E K^{-1} \mathbf{u}_1 = (K^{-1} \mathbf{u}_2)^\top E (K^{-1} \mathbf{u}_1) = \mathbf{x}_2^\top E \mathbf{x}_1$.
Yes, correct.

And $E$ from Question A:
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
Bottom right is 1. Correct.

One final check on arithmetic.
$\mathbf{x}_1 = (0, -0.5, 1)$.
$E \mathbf{x}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.
$1(0) + 2(-0.5) + 0 = -1$.
$2(0) + 0(-0.5) - 2(1) = -2$.
$0(0) + 2(-0.5) + 1(1) = 0$.
Correct.

$\mathbf{x}_2 = (0.4, -0.2, 1)$.
$\mathbf{x}_2^\top (E \mathbf{x}_1) = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$.
Correct.

The residual is 0.

Wait, is it possible the question implies a non-zero residual because the points are not perfect?
"The images contain two corresponding keypoints...".
"Question A: Compute E so that, for a perfect correspondence...".
This phrasing suggests that the given points ARE the perfect correspondences, or at least the ones we should test.
If they were not perfect, we would get a non-zero value.
But we got exactly 0. So they are perfect.
The answer is 0.

One detail: "residual of the Fundamental Matrix constraint".
Usually, the constraint is $x_2^T F x_1 = 0$.
So the residual is the value of this expression.
Sometimes residual is defined as the distance, e.g. $|x_2^T F x_1| / \sqrt{F_{12}^2 + F_{22}^2}$ or something.
But "Compute the residual ... for the correspondence" usually means the scalar value that should be zero.
Given the hint "You don't need to explicitly assemble the Fundamental Matrix", it points to the algebraic residual.
If it were geometric distance, we would need the epipolar line, which involves F.
Although we could find the line in normalized coordinates: $l_2 = E x_1 = (-1, -2, 0)^T$.
The distance of $x_2$ to $l_2$ would be $|l_2^T x_2| / ||l_2||$.
$l_2^T x_2 = 0$. So distance is 0.
So regardless of whether it's algebraic or geometric, the answer is 0.
I will stick to the algebraic residual as it is the direct value of the constraint equation.

Final check of the question text.
"Compute the residual of the Fundamental Matrix constraint for the correspondence ($\mathbf{x}_1$, $\mathbf{x}_2$)."
Yes.

Steps to write:
1. Identify pixel coordinates $\mathbf{u}_1 = [400, 200, 1]^T$ and $\mathbf{u}_2 = [480, 260, 1]^T$.
2. State the constraint $\mathbf{u}_2^T F \mathbf{u}_1$.
3. Explain that $F = K^{-T} E K^{-1}$.
4. Show that $\mathbf{u}_2^T F \mathbf{u}_1 = \mathbf{x}_2^T E \mathbf{x}_1$ where $\mathbf{x} = K^{-1}\mathbf{u}$.
5. Compute $\mathbf{x}_1$ and $\mathbf{x}_2$.
6. Compute the product.
7. Result is 0.

The matrix $K$ is:
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.
Inverse:
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$.
$\mathbf{x}_1 = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 2-2 \\ 1-1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$.
$\mathbf{x}_2 = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 480 \\ 260 \\ 1 \end{bmatrix} = \begin{bmatrix} 2.4-2 \\ 1.3-1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}$.
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
$E \mathbf{x}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$.
$\mathbf{x}_2^T (E \mathbf{x}_1) = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$.

Everything seems solid.

One small check: is $\mathbf{x}_1$ in $I_1$ and $\mathbf{x}_2$ in $I_2$?
Yes, problem says "$\mathbf{x}_1 = (400, 200)^\top$ (in $I_1$) and $\mathbf{x}_2 = (480, 260)^\top$ (in $I_2$)".
So $\mathbf{u}_1$ corresponds to camera 1 and $\mathbf{u}_2$ to camera 2.
The constraint is $\mathbf{u}_2^T F \mathbf{u}_1 = 0$.
This matches my derivation.

Also, just to ensure no sign errors in $E$.
$E = [t]_\times R$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
$t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$.
$E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
Row 1: $0(0) + (-2)(0) + 1(-1) = -1$.
$0(0) + (-2)(1) + 1(0) = -2$.
$0(1) + (-2)(0) + 1(0) = 0$.
Row 1 is $(-1, -2, 0)$.
Row 2: $2(0) + 0(0) + 2(-1) = -2$.
$2(0) + 0(1) + 2(0) = 0$.
$2(1) + 0(0) + 2(0) = 2$.
Row 2 is $(-2, 0, 2)$.
Row 3: $(-1)(0) + (-2)(0) + 0(-1) = 0$.
$(-1)(0) + (-2)(1) + 0(0) = -2$.
$(-1)(1) + (-2)(0) + 0(0) = -1$.
Row 3 is $(0, -2, -1)$.
$E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.
Scaled by -1: $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
This matches Question A answer.

The residual calculation is robust.
Final Answer is 0.
I will write down the solution now.
