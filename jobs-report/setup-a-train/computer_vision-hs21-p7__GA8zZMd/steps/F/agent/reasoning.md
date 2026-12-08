The user wants to solve Question F of the exam.
Question F asks to:
1. Compute the 3D point position $\mathbf{X}$ assuming it lies on the plane $z=3$ (in world coordinates, since $C_1$ is at the origin).
2. Compute its 2D reprojection in image $I_2$ given the estimated 3D point.
3. Compute the reprojection residual in pixels compared to the observed $\mathbf{x}_2$.

Given:
- $C_1 = [I|0]$
- $C_2 = [R|t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$
- $\mathbf{x}_1 = (400, 200)^\top$ in $I_1$.
- $\mathbf{x}_2 = (480, 260)^\top$ in $I_2$.
- Plane: $z=3$ (This refers to the world coordinate system, as $C_1$ defines the world frame).

Step 1: Reproject $\mathbf{x}_1$ to a ray.
Since $C_1 = [I|0]$, the projection is $\mathbf{x}_1 = K \mathbf{X}_1$ where $\mathbf{X}_1 = \mathbf{X}_{world}$ because $C_1$ is at the origin.
So, $\mathbf{X}_{world} = \lambda K^{-1} \mathbf{x}_1^{hom}$ for some depth $\lambda$.
Let's compute the ray direction.
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$
$\mathbf{x}_1^{hom} = (400, 200, 1)^\top$.
Ray direction $\mathbf{d} = K^{-1} \mathbf{x}_1^{hom} = \begin{bmatrix} 400/200 - 2 \\ 200/200 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 2-2 \\ 1-1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$.

So any point on the ray is $\mathbf{X} = \lambda \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$.
The 3D coordinates are $(0, -0.5\lambda, \lambda)$.

Step 2: Intersect with plane $z=3$.
The $z$-coordinate of $\mathbf{X}$ is $\lambda$.
So $\lambda = 3$.
The 3D point is $\mathbf{X} = \begin{bmatrix} 0 \\ -0.5(3) \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix}$.

Step 3: Reproject $\mathbf{X}$ into image $I_2$.
The projection into $I_2$ is $\mathbf{x}_{2, rep} = P_2 \mathbf{X}$.
$P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}$.
$\mathbf{X} = (0, -1.5, 3, 1)^\top$.
$\mathbf{x}_{2, rep}^{hom} = P_2 \mathbf{X} = \begin{bmatrix} -400(0) + 0(-1.5) + 200(3) + 400(1) \\ -300(0) + 200(-1.5) + 0(3) + 800(1) \\ -1(0) + 0(-1.5) + 0(3) + 2(1) \end{bmatrix} = \begin{bmatrix} 600 + 400 \\ -300 + 800 \\ 2 \end{bmatrix} = \begin{bmatrix} 1000 \\ 500 \\ 2 \end{bmatrix}$.

Convert to pixel coordinates by dividing by the last coordinate (homogeneous coordinate):
$\mathbf{x}_{2, rep} = \begin{bmatrix} 1000/2 \\ 500/2 \\ 1 \end{bmatrix} = \begin{bmatrix} 500 \\ 250 \\ 1 \end{bmatrix}$.
So the reprojection is $(500, 250)^\top$.

Step 4: Compute reprojection residual.
Observed $\mathbf{x}_2 = (480, 260)^\top$.
Residual $\mathbf{r} = \mathbf{x}_{2, rep} - \mathbf{x}_2 = \begin{bmatrix} 500 \\ 250 \end{bmatrix} - \begin{bmatrix} 480 \\ 260 \end{bmatrix} = \begin{bmatrix} 20 \\ -10 \end{bmatrix}$.
The question asks for "its 2D reprojection residual in pixels compared to $\mathbf{x}_2$ in image $I_2$".
Usually residual is observed - estimated, or estimated - observed. The magnitude or vector is fine. I will provide the vector.
Let's double check calculations.
$\lambda = 3$.
$\mathbf{X} = (0, -1.5, 3)$.
$P_2 \mathbf{X} = \dots$
Row 1: $-400(0) + 0 + 200(3) + 400 = 1000$. Correct.
Row 2: $-300(0) + 200(-1.5) + 0 + 800 = -300 + 800 = 500$. Correct.
Row 3: $0 + 0 + 0 + 2(1) = 2$. Correct.
Homogeneous division: $(500, 250)$.
Observed: $(480, 260)$.
Residual: $(500-480, 250-260) = (20, -10)$.

Wait, is $z=3$ in world coordinates?
$C_1 = [I|0]$, so world coordinates are camera 1 coordinates.
The plane is $z=3$ in world space.
Yes, this is correct.

Let's write down the steps clearly.
1. Reproject $\mathbf{x}_1$ to world coordinates along a ray.
2. Intersect ray with plane $z=3$ to find $\mathbf{X}$.
3. Project $\mathbf{X}$ to $I_2$ to find $\mathbf{x}_{2, rep}$.
4. Compute residual $\mathbf{x}_{2, rep} - \mathbf{x}_2$.

Check if $P_2$ is correct.
$P_2 = K [R|t]$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$, $t = (-2, 1, 2)^\top$.
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.
$P_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix} = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}$. Correct.

Check $\mathbf{x}_1$ to ray.
$\mathbf{x}_1 = (400, 200)$.
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$.
$K^{-1} (400, 200, 1)^\top = (400/200 - 2, 200/200 - 1.5, 1)^\top = (0, -0.5, 1)^\top$. Correct.
Ray $\mathbf{X} = \lambda (0, -0.5, 1)^\top$.
Plane $z=3 \implies \lambda = 3$.
$\mathbf{X} = (0, -1.5, 3)^\top$. Correct.

Check reprojection.
$P_2 (0, -1.5, 3, 1)^\top$.
$x = -400(0) + 0(-1.5) + 200(3) + 400(1) = 600 + 400 = 1000$.
$y = -300(0) + 200(-1.5) + 0(3) + 800(1) = -300 + 800 = 500$.
$w = -1(0) + 0(-1.5) + 0(3) + 2(1) = 2$.
Pixel coords: $(1000/2, 500/2) = (500, 250)$. Correct.

Residual:
$\mathbf{x}_{rep} = (500, 250)^\top$.
$\mathbf{x}_{obs} = (480, 260)^\top$.
Residual = $(500 - 480, 250 - 260) = (20, -10)^\top$.

Everything seems solid. I will structure the answer clearly.
1. Reprojection of $\mathbf{x}_1$ to 3D.
2. Intersection with plane.
3. Reprojection to $I_2$.
4. Residual calculation.
I will use Markdown and LaTeX as requested.
No extra text. Just the solution.
The format should be `/app/answers/F.md`.
I'll output the content for F.md.
The question asks for "2D reprojection residual in pixels compared to $\mathbf{x}_2$".
I'll state it as $\mathbf{r} = \mathbf{x}_{2, \text{rep}} - \mathbf{x}_2 = (20, -10)^\top$.
Or maybe $\mathbf{x}_2 - \mathbf{x}_{2, \text{rep}}$. It doesn't matter as long as I specify. I'll do observed - estimated to be safe, or just state both. Usually residual is observed - predicted.
Observed: 480, 260. Predicted: 500, 250.
Residual: -20, 10.
I'll just write the vector $(20, -10)^\top$ and specify it's $\mathbf{x}_{2, \text{rep}} - \mathbf{x}_2$.
Let's stick to $\mathbf{x}_{2, \text{rep}} - \mathbf{x}_2$ as computed.
Actually, standard is often $y - \hat{y}$ or $\hat{y} - y$. I'll write $\Delta x = 20, \Delta y = -10$.
I'll write $\mathbf{r} = \mathbf{x}_{2, \text{rep}} - \mathbf{x}_2 = \begin{bmatrix} 20 \\ -10 \end{bmatrix}$.

One final check on arithmetic:
$200 \times 3 = 600$.
$400 \times 1 = 400$.
$600 + 400 = 1000$.
$1000 / 2 = 500$.
$200 \times (-1.5) = -300$.
$800 \times 1 = 800$.
$-300 + 800 = 500$.
$500 / 2 = 250$.
$480 - 500 = -20$.
$260 - 250 = 10$.
Residual vector is $(20, -10)$ or $(-20, 10)$. I will provide the steps clearly.
The text says "Compute the 3D point position and its 2D reprojection residual in pixels compared to $\mathbf{x}_2$ in image $I_2$."
So 3D point is $(0, -1.5, 3)^\top$.
Residual is $(20, -10)^\top$.
I'm ready.
I will generate the response now.
I'll make sure to include the steps and final answers clearly.
The prompt asks for rigorous reasoning.
I'll write:
1. Reproject $\mathbf{x}_1$ to camera 1 coordinates (which are world coordinates since $C_1 = [I|0]$).
2. Use the plane constraint $z=3$ to find the exact 3D point.
3. Project the 3D point into camera 2 using $P_2$.
4. Compute the difference between the reprojected point and $\mathbf{x}_2$.
This covers all bases.
Final check on the matrix multiplication for $P_2$:
Row 3 of $P_2$ is $(-1, 0, 0, 2)$.
Dot product with $(0, -1.5, 3, 1)$ is $-1(0) + 0 + 0 + 2(1) = 2$. Correct.
Everything is consistent.
Proceeding.
I will write the answer in Markdown.
Done.
