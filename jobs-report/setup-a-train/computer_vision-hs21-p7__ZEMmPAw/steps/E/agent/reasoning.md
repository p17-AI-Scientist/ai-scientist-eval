The question asks for the residual of the Fundamental Matrix constraint for the correspondence $(\mathbf{x}_1, \mathbf{x}_2)$.
The constraint is $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$.
The residual is simply the value $\mathbf{x}_2^\top F \mathbf{x}_1$.
The hint says: "You don't need to explicitly assemble the Fundamental Matrix."

We know that $\mathbf{x}_2^\top F \mathbf{x}_1 = \mathbf{x}_2^\top K^{-\top} E K^{-1} \mathbf{x}_1 = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
So we can compute the residual by converting the pixel coordinates to normalized coordinates and then applying the Essential matrix.

Given:
$\mathbf{x}_1 = (400, 200)^\top$
$\mathbf{x}_2 = (480, 260)^\top$

Intrinsic matrix $K$:
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$

Essential matrix $E$:
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$

Let's compute the normalized coordinates $\hat{\mathbf{x}}_1$ and $\hat{\mathbf{x}}_2$.
$\hat{\mathbf{x}}_1 = K^{-1} \mathbf{x}_1$
$\hat{\mathbf{x}}_2 = K^{-1} \mathbf{x}_2$

Actually, it's easier to compute $K^{-1} \mathbf{x}$ directly.
For a point $\mathbf{x} = (u, v)^\top$, $\hat{\mathbf{x}} = ( (u-c_x)/f_x, (v-c_y)/f_y, 1 )^\top$.
Here $f_x = f_y = 200$, $c_x = 400$, $c_y = 300$.

For $\mathbf{x}_1 = (400, 200)^\top$:
$\hat{\mathbf{x}}_1 = \begin{bmatrix} (400-400)/200 \\ (200-300)/200 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$

For $\mathbf{x}_2 = (480, 260)^\top$:
$\hat{\mathbf{x}}_2 = \begin{bmatrix} (480-400)/200 \\ (260-300)/200 \\ 1 \end{bmatrix} = \begin{bmatrix} 80/200 \\ -40/200 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}$

Now compute the residual $r = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
First, compute $E \hat{\mathbf{x}}_1$:
$E \hat{\mathbf{x}}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 1(0) + 2(-0.5) + 0(1) \\ 2(0) + 0(-0.5) - 2(1) \\ 0(0) + 2(-0.5) + 1(1) \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$

Then compute $\hat{\mathbf{x}}_2^\top (E \hat{\mathbf{x}}_1)$:
$r = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix} = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 + 0 = 0$.

Wait, the residual is exactly 0?
Let me double check the calculations.
$\mathbf{x}_1 = (400, 200)^\top$
$\hat{\mathbf{x}}_1 = (0, -0.5, 1)^\top$

$\mathbf{x}_2 = (480, 260)^\top$
$\hat{\mathbf{x}}_2 = (0.4, -0.2, 1)^\top$

$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$

$E \hat{\mathbf{x}}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$
$\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$.

The residual is indeed 0.
Let's check if the correspondence is perfectly consistent with the Essential matrix.
Epipolar line in image 2: $\mathbf{l}_2 = E \hat{\mathbf{x}}_1 = (-1, -2, 0)^\top$.
Equation of line: $-1 \cdot \hat{u}_2 - 2 \cdot \hat{v}_2 + 0 \cdot 1 = 0 \implies \hat{u}_2 + 2\hat{v}_2 = 0$.
For $\hat{\mathbf{x}}_2 = (0.4, -0.2, 1)^\top$, $0.4 + 2(-0.2) = 0.4 - 0.4 = 0$.
Yes, it lies on the epipolar line.

Wait, the question asks for the residual of the Fundamental Matrix constraint.
The residual is $\mathbf{x}_2^\top F \mathbf{x}_1$.
Since $\mathbf{x}_2^\top F \mathbf{x}_1 = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$, and we just computed this to be 0, the residual is 0.

Let's write down the steps clearly.
1. Recall that the Fundamental Matrix constraint $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$ is equivalent to the Essential Matrix constraint in normalized coordinates $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$.
2. Convert pixel coordinates $\mathbf{x}_1, \mathbf{x}_2$ to normalized coordinates $\hat{\mathbf{x}}_1, \hat{\mathbf{x}}_2$ using the inverse of the intrinsic matrix $K$.
3. Compute the residual $r = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
4. Show the calculations.

Is there any ambiguity? "Compute the residual of the Fundamental Matrix constraint for the correspondence ($\mathbf{x}_1$, $\mathbf{x}_2$)."
Residual usually means the value of the left-hand side of the equation. So $r = \mathbf{x}_2^\top F \mathbf{x}_1$.
Since it equals 0, the residual is 0.

Let's double check $E$.
$E = [t]_\times R$.
$t = (-2, 1, 2)^\top$.
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
$E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.
Scaling so bottom-right is 1: multiply by -1.
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$. This matches.

Let's double check normalized coordinates.
$f_x = 200, f_y = 200, c_x = 400, c_y = 300$.
$\mathbf{x}_1 = (400, 200)^\top \implies \hat{\mathbf{x}}_1 = ((400-400)/200, (200-300)/200, 1)^\top = (0, -0.5, 1)^\top$.
$\mathbf{x}_2 = (480, 260)^\top \implies \hat{\mathbf{x}}_2 = ((480-400)/200, (260-300)/200, 1)^\top = (0.4, -0.2, 1)^\top$.

Let's double check $E \hat{\mathbf{x}}_1$.
$\begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$. Matches.

Let's double check $\hat{\mathbf{x}}_2^\top (-1, -2, 0)^\top$.
$0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$. Matches.

So the residual is 0.

I will structure the answer as follows:
1. State the relationship between Fundamental and Essential matrices: $\mathbf{x}_2^\top F \mathbf{x}_1 = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
2. Compute normalized coordinates for $\mathbf{x}_1$ and $\mathbf{x}_2$.
3. Compute the product $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
4. Conclude that the residual is 0.

Wait, is there any chance "residual" implies something else? In bundle adjustment, residual is usually $x - \hat{x}$. But here it says "residual of the Fundamental Matrix constraint", which strongly implies $\mathbf{x}_2^\top F \mathbf{x}_1$.
Also, the hint "You don't need to explicitly assemble the Fundamental Matrix" supports computing it in normalized coordinates.

Let's quickly check if I should write the residual as a squared value? Usually "residual" is just the value. I'll stick to 0.

One minor point: what if the question expects the answer in pixel coordinates?
$\mathbf{x}_2^\top F \mathbf{x}_1 = 0$ is scale invariant, so it's exactly 0.
I will explicitly show the conversion and the multiplication.

Let's re-verify the matrix multiplication for $E$:
Row 1: $1(0) + 2(-0.5) + 0(1) = -1$. Correct.
Row 2: $2(0) + 0(-0.5) - 2(1) = -2$. Correct.
Row 3: $0(0) + 2(-0.5) + 1(1) = 0$. Correct.

Dot product with $\hat{\mathbf{x}}_2 = (0.4, -0.2, 1)$:
$0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 = 0$. Correct.

Everything is solid. I will write the answer.
Format: Markdown.
LaTeX math.
Rigorous reasoning.
Only the file content.
Done. 
I will formulate the response now. 
Structure:
- State that the Fundamental constraint $\mathbf{x}_2^\top F \mathbf{x}_1$ is equivalent to the Essential constraint $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$ due to $\mathbf{x} = K\hat{\mathbf{x}}$ and $F = K^{-\top}EK^{-1}$.
- Calculate $\hat{\mathbf{x}}_1$ and $\hat{\mathbf{x}}_2$.
- Calculate $E \hat{\mathbf{x}}_1$.
- Calculate the dot product with $\hat{\mathbf{x}}_2$.
- State the final residual is 0.
All steps are clear.
Proceed. 
Self-Correction/Verification during thought:
Could there be a sign error in $E$?
$E = [t]_\times R$.
$t = (-2, 1, 2)$.
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
$E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.
Scaling by -1 gives $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
This is correct.

What if the problem implies $F = K^{-\top} E K^{-1}$ but we don't need to compute $F$? Yes, that's exactly the hint.
The computation is robust.
Final answer is 0.
I will write it out carefully.
One detail: $\mathbf{x}_1$ and $\mathbf{x}_2$ are given as column vectors $(400, 200)^\top$.
Normalized: $\hat{\mathbf{x}}_1 = (0, -0.5, 1)^\top$.
$\hat{\mathbf{x}}_2 = (0.4, -0.2, 1)^\top$.
All good.
Output matches requirements.
Proceeding. 
Generating response. 
[Done] 
Output Generation. 
(Self-Correction/Refinement during drafting)
Wait, should I explicitly write out $F$ just in case? The hint says "You don't need to", so it's better to follow the hint and show the normalized coordinate approach, as it's more elegant and less prone to arithmetic errors with large numbers. I will stick to the normalized approach.
I will also explicitly state the formula $\mathbf{x}_2^\top F \mathbf{x}_1 = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1$.
Everything is ready.
Final check of the question: "Compute the residual of the Fundamental Matrix constraint for the correspondence ($\mathbf{x}_1$, $\mathbf{x}_2$)."
Yes, residual = $\mathbf{x}_2^\top F \mathbf{x}_1$.
Result = 0.
Done. 
Proceeds. 
[Output Generation] -> *See response.* 
(Note: I'll make sure the formatting matches exactly what's requested.)
All good. 
Output matches. 
Done. 
[Final Check]
$C_1 = [I|0]$, $C_2 = [R|t]$.
$E = [t]_\times R$.
$t = (-2, 1, 2)$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.
$\hat{\mathbf{x}}_1 = (0, -0.5, 1)$.
$\hat{\mathbf{x}}_2 = (0.4, -0.2, 1)$.
$\hat{\mathbf{x}}_2^T E \hat{\mathbf{x}}_1 = 0.4(-1) + (-0.2)(-2) + 1(0) = 0$.
Correct.
All steps verified.
Ready. 
Output Generation. 
(Note: I will ensure the markdown is clean and directly answers the prompt.)
Done. 
[Output Generation]
