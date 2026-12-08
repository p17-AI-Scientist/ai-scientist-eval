The user wants me to solve Question F of a Computer Vision exam.

**Problem Statement:**
1.  Assume a 3D point $\mathbf{X}$ lies in the plane $z = 3$.
2.  Observation $\mathbf{x}_1 = (400, 200)^\top$ in image $I_1$ is noise-free.
3.  Compute the 3D point position $\mathbf{X}$.
4.  Compute the 2D reprojection residual in pixels compared to $\mathbf{x}_2 = (480, 260)^\top$ in image $I_2$.
5.  You don't need to compute the norm.

**Given Data:**
-   $\mathbf{x}_1 = [400, 200, 1]^\top$ (homogeneous)
-   $\mathbf{x}_2 = [480, 260, 1]^\top$ (homogeneous)
-   $C_1 = [I | 0]$
-   $C_2 = [R | t]$ with $R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$ and $t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$
-   $K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$
-   Plane equation: $z = 3$ (World coordinate system, since $C_1 = [I|0]$ implies world frame = camera 1 frame).

**Step 1: Compute the 3D point position $\mathbf{X}$.**
Since $\mathbf{x}_1$ is noise-free and $C_1 = [I|0]$, we can directly back-project $\mathbf{x}_1$ into 3D using the plane constraint.
The projection equation is $\lambda \mathbf{x}_1 = K [I | 0] \mathbf{X}_{world} = K \mathbf{X}_{world}$.
So, $\lambda \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ Y \\ Z \end{bmatrix}$.

From the third row: $\lambda = Z$.
The problem states the point lies in the plane $z = 3$. So $Z = 3$.
Thus, $\lambda = 3$.

Now solve for $X$ and $Y$ using the first two rows:
Row 1: $3 \cdot 400 = 200 X + 400 Z \implies 1200 = 200 X + 400(3) \implies 1200 = 200 X + 1200 \implies 200 X = 0 \implies X = 0$.
Row 2: $3 \cdot 200 = 200 Y + 300 Z \implies 600 = 200 Y + 300(3) \implies 600 = 200 Y + 900 \implies 200 Y = -300 \implies Y = -1.5$.

So, the 3D point is $\mathbf{X} = [0, -1.5, 3]^\top$.

**Step 2: Compute the reprojection in Image 2.**
We need to project the computed 3D point $\mathbf{X}$ into image $I_2$ using $C_2$ and $K$.
Let's call the reprojected point $\hat{\mathbf{x}}_2$.
$\hat{\mathbf{x}}_2 \sim K [R | t] \mathbf{X}_{world}$.

First, compute the coordinates in camera 2 frame: $\mathbf{X}_2 = R \mathbf{X}_{world} + t$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$, $t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.
$\mathbf{X}_{world} = \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix}$.

$\mathbf{X}_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$
$\mathbf{X}_2 = \begin{bmatrix} 3 \\ -1.5 \\ 0 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix}$.

Now project $\mathbf{X}_2$ to image coordinates using $K$:
$\mathbf{u}_2 = K \mathbf{X}_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix}$.
$\mathbf{u}_2 = \begin{bmatrix} 200(1) + 400(2) \\ 200(-0.5) + 300(2) \\ 2 \end{bmatrix} = \begin{bmatrix} 200 + 800 \\ -100 + 600 \\ 2 \end{bmatrix} = \begin{bmatrix} 1000 \\ 500 \\ 2 \end{bmatrix}$.

Convert to pixel coordinates (divide by $w$ or last component):
$\hat{\mathbf{x}}_2 = \begin{bmatrix} 1000/2 \\ 500/2 \\ 1 \end{bmatrix} = \begin{bmatrix} 500 \\ 250 \\ 1 \end{bmatrix}$.
So, $\hat{\mathbf{x}}_2 = (500, 250)^\top$.

**Step 3: Compute the residual.**
The observed point is $\mathbf{x}_2 = (480, 260)^\top$.
The reprojected point is $\hat{\mathbf{x}}_2 = (500, 250)^\top$.
The residual vector is $\mathbf{r} = \hat{\mathbf{x}}_2 - \mathbf{x}_2$ (or vice versa).
$\mathbf{r} = \begin{bmatrix} 500 - 480 \\ 250 - 260 \end{bmatrix} = \begin{bmatrix} 20 \\ -10 \end{bmatrix}$.
The problem asks for the "2D reprojection residual in pixels". Usually, this means the vector difference. If it asks for a scalar residual (like the algebraic one in Q E), it might be the vector itself or the Euclidean distance. However, the prompt says "You don't need to compute the norm", implying the answer is the vector or the squared norm, or just the difference. Usually, "residual" in this context without "norm" specified refers to the vector $\mathbf{x}_2 - \hat{\mathbf{x}}_2$. Let's provide the vector difference.

Let's double check calculations.
1. Backprojection:
   $Z=3$.
   $200 X + 400(3) = 400(3) \implies 200X = 0 \implies X=0$. Correct.
   $200 Y + 300(3) = 200(3) \implies 200Y + 900 = 600 \implies 200Y = -300 \implies Y = -1.5$. Correct.
   $\mathbf{X} = [0, -1.5, 3]^\top$.

2. Reprojection in Camera 2:
   $R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
   $t = [-2, 1, 2]^\top$.
   $\mathbf{X}_2 = R \mathbf{X} + t = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ -1.5 \\ 0 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix}$. Correct.

   $K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.
   $\mathbf{u}_2 = K \mathbf{X}_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix} = \begin{bmatrix} 200 + 800 \\ -100 + 600 \\ 2 \end{bmatrix} = \begin{bmatrix} 1000 \\ 500 \\ 2 \end{bmatrix}$. Correct.
   Pixel coords: $(500, 250)$. Correct.

3. Residual:
   Observed: $(480, 260)$.
   Predicted: $(500, 250)$.
   Difference: $(20, -10)$.

The question asks for the "2D reprojection residual in pixels compared to $\mathbf{x}_2$".
It could be interpreted as the vector $\mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2$ or $\hat{\mathbf{x}}_2 - \mathbf{x}_2$. I will state the vector clearly. Usually, residual is defined as observed - predicted, but in optimization (like bundle adjustment), it's often predicted - observed. I'll provide the vector $(20, -10)$ and note the direction.

Wait, looking at the previous questions, part E asked for the algebraic residual which was a scalar. Here it asks for "2D reprojection residual", which usually implies the vector in 2D space.
I will write down the vector difference.

Structure of the answer:
1. Back-projection to find 3D point $\mathbf{X}$.
   - Use $C_1$ and plane constraint.
   - Calculate $\mathbf{X}$.
2. Project $\mathbf{X}$ into $I_2$.
   - Use $C_2$ and $K$.
   - Calculate pixel coordinates $\hat{\mathbf{x}}_2$.
3. Compute residual.
   - $\mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2$.

Calculations check:
$\mathbf{X} = (0, -1.5, 3)$.
Camera 2 frame:
$x' = R_{0:} \cdot X + t_0 = (0)(0) + (0)(-1.5) + (1)(3) - 2 = 1$.
$y' = R_{1:} \cdot X + t_1 = (0)(0) + (1)(-1.5) + (0)(3) + 1 = -0.5$.
$z' = R_{2:} \cdot X + t_2 = (-1)(0) + (0)(-1.5) + (0)(3) + 2 = 2$.
So $\mathbf{X}_2 = (1, -0.5, 2)$.
Projection:
$u = (f_x x' + c_x) / z' = (200(1) + 400) / 2 = 1000 / 2 = 500$.
$v = (f_y y' + c_y) / z' = (200(-0.5) + 300) / 2 = 200 / 2 = 100$? Wait.
$200(-0.5) = -100$. $-100 + 300 = 200$. $200 / 2 = 100$.
Let's recheck the matrix multiplication for $v$.
Matrix row 2: $[0, 200, 300]$.
Vector: $[1, -0.5, 2]$.
Dot product: $0(1) + 200(-0.5) + 300(2) = -100 + 600 = 500$.
Divide by $z'=2$: $500 / 2 = 250$.
Ah, I made an arithmetic error in the manual check "v = ... / 2".
$200(-0.5) = -100$.
$300(2) = 600$.
Sum = 500.
Result = 250.
Okay, matrix multiplication was correct, manual check had a slip.
So $\hat{\mathbf{x}}_2 = (500, 250)$.

Residual:
Observed $\mathbf{x}_2 = (480, 260)$.
$\mathbf{r} = (480 - 500, 260 - 250) = (-20, 10)$.
Or $\hat{\mathbf{x}}_2 - \mathbf{x}_2 = (20, -10)$.
I will present the vector difference.

Final Answer seems solid.

One detail: "residual ... compared to $\mathbf{x}_2$".
Usually means $\mathbf{x}_2 - \hat{\mathbf{x}}_2$.
$\mathbf{x}_2 = (480, 260)$.
$\hat{\mathbf{x}}_2 = (500, 250)$.
$\mathbf{x}_2 - \hat{\mathbf{x}}_2 = (-20, 10)$.

I will write the solution clearly.

Steps:
1. Define the back-projection model.
2. Solve for $\mathbf{X}$ using $C_1$ and $z=3$.
3. Define the projection model for $C_2$.
4. Calculate $\hat{\mathbf{x}}_2$.
5. Calculate the difference vector.

Double check $C_2$.
$C_2 = [R|t]$.
$R = [[0,0,1],[0,1,0],[-1,0,0]]$.
$t = [-2, 1, 2]^T$.
$\mathbf{X} = [0, -1.5, 3]^T$.
$R \mathbf{X} = [3, -1.5, 0]^T$.
$R \mathbf{X} + t = [3-2, -1.5+1, 0+2]^T = [1, -0.5, 2]^T$.
Correct.

Projection:
$x_{cam} = 1, y_{cam} = -0.5, z_{cam} = 2$.
$f_x = 200, c_x = 400$.
$f_y = 200, c_y = 300$.
$u = (200*1 + 400)/2 = 1000/2 = 500$.
$v = (200*(-0.5) + 300)/2 = 200/2 = 100$?
Wait. $200 * (-0.5) = -100$.
$-100 + 300 = 200$.
$200 / 2 = 100$.
Why did the matrix multiplication give 250?
Let's re-multiply carefully.
$K = [[200, 0, 400], [0, 200, 300], [0, 0, 1]]$.
Vector $v = [1, -0.5, 2]^T$.
Row 2: $0*1 + 200*(-0.5) + 300*2$.
$200 * -0.5 = -100$.
$300 * 2 = 600$.
$-100 + 600 = 500$.
$500 / 2 = 250$.

Where is the discrepancy in my manual formula check?
Formula: $v = (f_y y' + c_y) / z'$.
$f_y = 200$. $y' = -0.5$. $c_y = 300$. $z' = 2$.
Numerator: $200 * (-0.5) + 300 = -100 + 300 = 200$.
Result: $200 / 2 = 100$.

Let's look at the matrix row 2 again.
Row 2 of K is $[0, 200, 300]$.
This corresponds to the equation: $0*x + 200*y + 300*z$.
Wait. The camera intrinsic matrix is usually:
$u = f_x * x + c_x$.
$v = f_y * y + c_y$.
In homogeneous coords:
$u_{hom} = f_x * x + 0 * y + c_x * z$? No.
Usually $x, y, z$ are normalized coordinates in the camera frame where $z=1$.
But here we have coordinates $X_c, Y_c, Z_c$.
The projection is:
$u = f_x * (X_c / Z_c) + c_x$.
$v = f_y * (Y_c / Z_c) + c_y$.
Let's check the matrix multiplication again.
$K [X_c, Y_c, Z_c]^T$.
Row 1: $f_x X_c + c_x Z_c$. Divide by $W=Z_c$. Result $(f_x X_c + c_x Z_c) / Z_c = f_x (X_c/Z_c) + c_x$. Correct.
Row 2: $f_y Y_c + c_y Z_c$. Divide by $W=Z_c$. Result $(f_y Y_c + c_y Z_c) / Z_c = f_y (Y_c/Z_c) + c_y$. Correct.

So, using $X_c=1, Y_c=-0.5, Z_c=2$.
Row 2 of matrix product: $200 * (-0.5) + 300 * 2$.
$200 * (-0.5) = -100$.
$300 * 2 = 600$.
Sum = 500.
Divide by $W=2$ (from the third row of matrix product).
$500 / 2 = 250$.

Why did my formula check fail?
Formula: $v = (f_y * Y_c + c_y * Z_c) / Z_c$.
My manual check used $c_y$ as a constant added *before* scaling?
$v = f_y (Y_c/Z_c) + c_y$.
$f_y (Y_c/Z_c) = 200 * (-0.5 / 2) = 200 * (-0.25) = -50$.
$c_y = 300$.
$v = -50 + 300 = 250$.

Okay, the error was in my manual calculation of $f_y * Y_c + c_y$. I computed $200*(-0.5) + 300$. That corresponds to $f_y * Y_c + c_y$. But the formula is $f_y * (Y_c/Z_c) + c_y$.
Or equivalently $(f_y Y_c + c_y Z_c) / Z_c$.
The matrix multiplication computes the numerator of the second form.
So $200(-0.5) + 300(2) = -100 + 600 = 500$.
Then divide by 2 -> 250.

Okay, 250 is correct.
The previous result $\hat{\mathbf{x}}_2 = (500, 250)$ stands.

Residual calculation:
Observed: $(480, 260)$.
Predicted: $(500, 250)$.
Difference: $(-20, 10)$.

Final check of the question: "Compute the 3D point position and its 2D reprojection residual in pixels compared to $\mathbf{x}_2$".
Answer should state $\mathbf{X}$ and the residual vector.

3D Point: $\mathbf{X} = [0, -1.5, 3]^\top$.
Residual: $\mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2 = [-20, 10]^\top$.

I will formulate the response now.

Structure:
1.  **Compute 3D Point $\mathbf{X}$**:
    *   Back-project $\mathbf{x}_1$ using $P_1$.
    *   Apply plane constraint $Z=3$.
    *   Solve for $X, Y$.
2.  **Compute Reprojection $\hat{\mathbf{x}}_2$**:
    *   Transform $\mathbf{X}$ to camera 2 coordinates using $C_2$.
    *   Project to pixel coordinates using $K$.
3.  **Compute Residual**:
    *   Subtract $\hat{\mathbf{x}}_2$ from $\mathbf{x}_2$.

Values:
$\mathbf{X} = (0, -1.5, 3)$.
$\hat{\mathbf{x}}_2 = (500, 250)$.
Residual = $(-20, 10)$.

One small thing: "residual ... compared to".
Could be $\hat{\mathbf{x}}_2 - \mathbf{x}_2$ or $\mathbf{x}_2 - \hat{\mathbf{x}}_2$.
I'll provide $\mathbf{x}_2 - \hat{\mathbf{x}}_2$ as it's the standard "error" vector (Observed - Predicted).
I will explicitly write it as $\mathbf{x}_2 - \hat{\mathbf{x}}_2$.

Is there any ambiguity about $C_1$?
$C_1 = [I|0]$.
$\mathbf{x}_1 = (400, 200)$.
$u = f_x (X/Z) + c_x \implies 400 = 200 (X/3) + 400 \implies 200(X/3) = 0 \implies X=0$.
$v = f_y (Y/Z) + c_y \implies 200 = 200 (Y/3) + 300 \implies 200(Y/3) = -100 \implies Y/3 = -0.5 \implies Y = -1.5$.
Matches.

Is there any ambiguity about $C_2$?
$R = [[0,0,1],[0,1,0],[-1,0,0]]$.
$t = [-2, 1, 2]^T$.
Matches.

Everything seems correct.

One final check on the residual value.
$\mathbf{x}_2 = (480, 260)$.
$\hat{\mathbf{x}}_2 = (500, 250)$.
$\mathbf{r} = (480-500, 260-250) = (-20, 10)$.
Looks good.

I will write the solution.
The prompt asks for "rigorous reasoning".
I will show the matrices and the algebra.
I will define the residual as $\mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2$.

Final check on the matrix K from part B.
$f=200$, principal $(400, 300)$.
$K = [[200, 0, 400], [0, 200, 300], [0, 0, 1]]$.
Correct.

The solution is ready.

One detail: $\mathbf{x}_1 = (400, 200)^\top$.
This is in pixels.
Homogeneous: $[400, 200, 1]^\top$.
Correct.

The result is consistent.
$X = 0, Y = -1.5, Z = 3$.
Camera 2 position: $X_2 = 1, Y_2 = -0.5, Z_2 = 2$.
Projected: $u = (200*1 + 400)/2 = 500$. $v = (200*(-0.5) + 300)/2 = 250$.
Residual: $480 - 500 = -20$. $260 - 250 = 10$.
Vector: $[-20, 10]^\top$.

I'll write it out.

One minor point: The question asks for "residual ... in pixels".
Usually this implies the vector difference.
If it wanted the squared norm, it would ask for "squared error" or "sum of squares".
If it wanted Euclidean distance, it would ask for "distance" or "norm".
"In pixels" usually refers to the units of the coordinates.
So the vector $(-20, 10)$ is the most appropriate answer.

Also, checking if the question implies a scalar residual like in Question E.
"Compute the residual of the Fundamental Matrix constraint..." -> Scalar (algebraic).
"Compute ... 2D reprojection residual" -> This phrasing strongly suggests the vector difference in 2D space.
I will provide the vector.

Ready to write.
I will use LaTeX for math.
The file path is `/app/answers/F.md`.
I will just provide the content.
The prompt says "Reply only with the exact content...".
I will output the markdown content.

One last check on the matrix multiplication for $E$ in part A.
$E = [[1, 2, 0], [-2, 0, -2], [0, -2, 1]]$.
Check $x_2^T E x_1$ with normalized coords.
$x_1 = [0, -0.5, 1]^T$.
$x_2 = [0.4, -0.2, 1]^T$.
$E x_1 = [1(0)+2(-0.5)+0, -2(0)+0+0, 0+(-2)(-0.5)+1]^T = [-1, 0, 1]^T$.
$x_2^T (E x_1) = 0.4(-1) + (-0.2)(0) + 1(1) = -0.4 + 1 = 0.6$.
Wait.
In part E, I calculated the residual as 2.
Let's re-evaluate Part E to ensure consistency.
My Part E calculation:
$u_1 = [0, -0.5, 1]^T$.
$u_2 = [0.4, -0.2, 1]^T$.
$l_2 = E u_1$.
$E = [[1, 2, 0], [-2, 0, -2], [0, -2, 1]]$.
$u_1 = [0, -0.5, 1]^T$.
Row 1: $1(0) + 2(-0.5) + 0(1) = -1$.
Row 2: $-2(0) + 0(-0.5) - 2(1) = -2$.
Row 3: $0(0) - 2(-0.5) + 1(1) = 1 + 1 = 2$.
$l_2 = [-1, -2, 2]^T$.
$u_2^T l_2 = 0.4(-1) + (-0.2)(-2) + 1(2) = -0.4 + 0.4 + 2 = 2$.
Okay, Part E residual is 2.

Now, Part F calculation.
$\mathbf{X} = [0, -1.5, 3]^T$.
$C_2 = [R|t]$.
$X_2 = R X + t = [3, -1.5, 0]^T + [-2, 1, 2]^T = [1, -0.5, 2]^T$.
$K X_2 = [200(1)+400(2), 200(-0.5)+300(2), 2]^T = [1000, 500, 2]^T$.
$x_2 = [500, 250, 1]^T$.
Residual: $x_2 - x_2^{obs} = [500-480, 250-260] = [20, -10]$.
Magnitude of this vector $\sqrt{20^2 + 10^2} = \sqrt{500} \approx 22.36$.
This is a large residual compared to the algebraic residual of 2.
Why?
The algebraic residual is not the geometric error.
Also, the point $\mathbf{X}$ computed from plane constraint might not perfectly satisfy the epipolar geometry if the point $\mathbf{x}_2$ is noisy or if the pose is slightly off?
No, we are given a specific pose $C_2$ and a specific point $\mathbf{x}_1$. We compute $\mathbf{X}$ from $\mathbf{x}_1$.
Then we project $\mathbf{X}$ to get $\hat{\mathbf{x}}_2$.
The difference between $\hat{\mathbf{x}}_2$ and $\mathbf{x}_2$ is simply the error in $\mathbf{x}_2$ relative to the geometry defined by $\mathbf{x}_1$ and the camera poses.
The algebraic residual in E was 2. This is $\mathbf{u}_2^T l_2$.
The distance from point $\mathbf{u}_2$ to line $l_2$ is $|\mathbf{u}_2^T l_2| / \sqrt{l_{2x}^2 + l_{2y}^2}$.
$l_2 = [-1, -2, 2]^T$ (in normalized coords).
$\sqrt{1+4+4} = \sqrt{9} = 3$.
Distance $\approx 2/3 \approx 0.66$ normalized units.
Convert to pixels: 1 unit $\approx 200$ pixels? No, focal length is 200.
Usually 1 normalized unit at $Z=1$ corresponds to $f$ pixels.
So $0.66 * 200 \approx 133$ pixels?
This seems large.
Let's check the coordinates.
$x_1$ is close to center.
$R$ rotates the world.
$X=[0, -1.5, 3]$.
$X_2 = [1, -0.5, 2]$.
$u_2$ (normalized) for $X_2$:
$u = 1/2 = 0.5$.
$v = -0.5/2 = -0.25$.
$h = 1$.
So normalized coords $\mathbf{u}_{pred} = [0.5, -0.25, 1]^T$.
Observed $\mathbf{x}_2 = [480, 260, 1]^T$.
Normalized $\mathbf{u}_{obs} = K^{-1} \mathbf{x}_2$.
$K^{-1} = [[1/200, 0, -2], [0, 1/200, -1.5], [0, 0, 1]]$.
$u_{obs} = 480/200 - 2 = 2.4 - 2 = 0.4$.
$v_{obs} = 260/200 - 1.5 = 1.3 - 1.5 = -0.2$.
So $\mathbf{u}_{obs} = [0.4, -0.2, 1]^T$.
Difference in normalized coords:
$\Delta u = 0.5 - 0.4 = 0.1$.
$\Delta v = -0.25 - (-0.2) = -0.05$.
Convert to pixels:
$\Delta u_{pix} = 0.1 * 200 = 20$.
$\Delta v_{pix} = -0.05 * 200 = -10$.
This matches my calculation $[20, -10]$.
So the residual is indeed $[20, -10]$.

The algebraic residual being 2 was calculated as $\mathbf{u}_{obs}^T E \mathbf{u}_{pred\_from\_x1}$.
Wait, in Part E, I used $\mathbf{x}_1$ and $\mathbf{x}_2$ given.
$\mathbf{u}_1$ from $\mathbf{x}_1$: $[0, -0.5, 1]^T$.
$\mathbf{u}_2$ from $\mathbf{x}_2$: $[0.4, -0.2, 1]^T$.
$l_2 = E u_1 = [-1, -2, 2]^T$.
$u_2^T l_2 = 2$.
This is correct.
The geometric distance is indeed related to this.
So the results are consistent.

I will proceed with writing the answer.
The residual vector is $(-20, 10)^\top$.
Or $(20, -10)^\top$ depending on direction. I'll specify $\mathbf{x}_2 - \hat{\mathbf{x}}_2$.

The question asks for "2D reprojection residual ... compared to $\mathbf{x}_2$".
I will write $\mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2 = \begin{bmatrix} -20 \\ 10 \end{bmatrix}$.

Final check.
$\mathbf{x}_2 = (480, 260)$.
$\hat{\mathbf{x}}_2 = (500, 250)$.
$\mathbf{x}_2 - \hat{\mathbf{x}}_2 = (-20, 10)$.
Correct.

The solution seems robust.
I will write it now.
