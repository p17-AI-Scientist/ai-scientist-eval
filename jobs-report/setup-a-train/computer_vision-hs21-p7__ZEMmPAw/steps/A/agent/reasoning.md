The problem asks for the Essential Matrix $E$ given two camera poses $C_1$ and $C_2$.
The epipolar constraint is $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$.
The cameras are given in the format $C = [R | t]$.
$C_1 = [I | 0]$, so $R_1 = I$, $t_1 = 0$.
$C_2 = [R | t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$.
So $R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$, $t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.

The relative rotation $R$ from camera 1 to camera 2 is $R = R_2 R_1^\top = R_2$.
The relative translation $t$ from camera 1 to camera 2 is $t = t_2 - R t_1 = t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.

The Essential Matrix is defined as $E = [t]_\times R$.
Let's compute $[t]_\times$:
$t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.
$[t]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$.

Now compute $E = [t]_\times R$:
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.

$E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 0\cdot0 + (-2)\cdot0 + 1\cdot(-1) & 0\cdot0 + (-2)\cdot1 + 1\cdot0 & 0\cdot1 + (-2)\cdot0 + 1\cdot0 \\ 2\cdot0 + 0\cdot0 + 2\cdot(-1) & 2\cdot0 + 0\cdot1 + 2\cdot0 & 2\cdot1 + 0\cdot0 + 2\cdot0 \\ (-1)\cdot0 + (-2)\cdot0 + 0\cdot(-1) & (-1)\cdot0 + (-2)\cdot1 + 0\cdot0 & (-1)\cdot1 + (-2)\cdot0 + 0\cdot0 \end{bmatrix}$
$E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.

Wait, let me double check the matrix multiplication.
Row 1 of $[t]_\times$: $(0, -2, 1)$
Col 1 of $R$: $(0, 0, -1)^\top \implies 0(0) + (-2)(0) + 1(-1) = -1$.
Col 2 of $R$: $(0, 1, 0)^\top \implies 0(0) + (-2)(1) + 1(0) = -2$.
Col 3 of $R$: $(1, 0, 0)^\top \implies 0(1) + (-2)(0) + 1(0) = 0$.
Row 1 of $E$: $(-1, -2, 0)$. Correct.

Row 2 of $[t]_\times$: $(2, 0, 2)$
Col 1 of $R$: $(0, 0, -1)^\top \implies 2(0) + 0(0) + 2(-1) = -2$.
Col 2 of $R$: $(0, 1, 0)^\top \implies 2(0) + 0(1) + 2(0) = 0$.
Col 3 of $R$: $(1, 0, 0)^\top \implies 2(1) + 0(0) + 2(0) = 2$.
Row 2 of $E$: $(-2, 0, 2)$. Correct.

Row 3 of $[t]_\times$: $(-1, -2, 0)$
Col 1 of $R$: $(0, 0, -1)^\top \implies -1(0) + (-2)(0) + 0(-1) = 0$.
Col 2 of $R$: $(0, 1, 0)^\top \implies -1(0) + (-2)(1) + 0(0) = -2$.
Col 3 of $R$: $(1, 0, 0)^\top \implies -1(1) + (-2)(0) + 0(0) = -1$.
Row 3 of $E$: $(0, -2, -1)$. Correct.

So $E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.

The problem asks to scale the solution so that the value in the bottom right corner is 1.
The bottom right corner is $-1$.
So we need to multiply $E$ by $-1$.
$E' = -E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.

Let's check if there's any ambiguity about the definition of $E$.
Sometimes $E = R [t]_\times$, but the standard definition is $E = [t]_\times R$.
With $E = [t]_\times R$, the epipolar constraint is $\mathbf{x}_2^\top E \mathbf{x}_1 = 0$.
Let's verify this.
For a 3D point $P$ in camera 1 coordinates, $P = (X, Y, Z)^\top$. Its projection in camera 1 is $\mathbf{x}_1 = K^{-1} (X, Y, Z)^\top$ (assuming normalized coordinates).
In camera 2, the point is $P' = R P + t$. Its projection is $\mathbf{x}_2 = K^{-1} (R P + t)$.
We want to eliminate $P$.
$\mathbf{x}_2 = K^{-1} (R K \mathbf{x}_1 + t)$.
So $K \mathbf{x}_2 = R K \mathbf{x}_1 + t \implies t = K \mathbf{x}_2 - R K \mathbf{x}_1$.
Take the cross product with $t$:
$[t]_\times K \mathbf{x}_2 = [t]_\times R K \mathbf{x}_1$.
Multiply by $\mathbf{x}_2^\top$:
$\mathbf{x}_2^\top [t]_\times K \mathbf{x}_2 = \mathbf{x}_2^\top [t]_\times R K \mathbf{x}_1$.
Since $a^\top [b]_\times a = 0$, the LHS is 0.
So $\mathbf{x}_2^\top [t]_\times R \mathbf{x}_1' = 0$, where $\mathbf{x}_1' = K \mathbf{x}_1$ and $\mathbf{x}_2' = K \mathbf{x}_2$ are homogeneous coordinates in normalized image planes.
Wait, if $\mathbf{x}_1$ and $\mathbf{x}_2$ are pixel coordinates, then $E_{pixel} = K^{-\top} E K^{-1}$.
But the problem states "Compute the Essential Matrix $E$ so that... $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$". It uses $\hat{\mathbf{x}}$, which usually denotes normalized coordinates (i.e., $\hat{\mathbf{x}} = K^{-1} \mathbf{x}$).
Since it asks for $E$ without specifying $F$, it implies $E$ for normalized coordinates.
And $E = [t]_\times R$ is correct for normalized coordinates.

Let me re-read carefully: "Compute the Essential Matrix $E$ so that, for a perfect correspondence ($\hat{\mathbf{x}}_1$, $\hat{\mathbf{x}}_2$), $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$."
Yes, $\hat{\mathbf{x}}$ are normalized coordinates. So $E = [t]_\times R$ is correct.

Let's double check the matrices.
$R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$
$t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$
$E = [t]_\times R_2 = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$
Scaling so bottom right is 1: multiply by -1.
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$

Let's check the determinant. Essential matrix must have determinant 0.
$\det(E) = 1(0 - (-4)) - 2(2 - 0) + 0 = 4 - 4 = 0$. Correct.
Also, singular values of $E$ should be $\sigma, \sigma, 0$.
Trace of $E E^\top$:
$E E^\top = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & 2 \\ 0 & -2 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 2 & 4 \\ 2 & 8 & 2 \\ 4 & 2 & 5 \end{bmatrix}$
Trace is $5+8+5 = 18$.
Since singular values are $\sigma, \sigma, 0$, trace of $E E^\top$ is $2\sigma^2$. So $\sigma^2 = 9$, $\sigma = 3$.
Let's check if $E E^\top v = 9 v$ for eigenvectors.
Actually, we know $E$ must satisfy $2 E E^\top E - \text{tr}(E E^\top) E = 0$.
Let's check for $E_{11}=1$:
$(2 E E^\top E)_{11} = 2 (E E^\top E)_{11}$.
$E E^\top = \begin{bmatrix} 5 & 2 & 4 \\ 2 & 8 & 2 \\ 4 & 2 & 5 \end{bmatrix}$
$E E^\top E = \begin{bmatrix} 5 & 2 & 4 \\ 2 & 8 & 2 \\ 4 & 2 & 5 \end{bmatrix} \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} = \begin{bmatrix} 9 & 18 & 0 \\ 18 & 10 & -14 \\ 14 & 18 & -9 \end{bmatrix}$
Wait, $(E E^\top E)_{11} = 9$.
$2(9) = 18$. $\text{tr}(E E^\top) E_{11} = 18 \times 1 = 18$. Matches!
So the Essential Matrix is correct.

Let's write down the solution clearly.

Steps:
1. Identify relative rotation $R$ and translation $t$ between the two cameras.
   $C_1 = [I|0] \implies R_1 = I, t_1 = 0$.
   $C_2 = [R|t] \implies R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.
   The relative transformation from camera 1 to camera 2 is $R = R_2 R_1^\top = R_2$ and $t = t_2 - R_2 t_1 = t_2$.
2. Construct the skew-symmetric matrix $[t]_\times$ for $t = (-2, 1, 2)^\top$.
   $[t]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$.
3. Compute the Essential Matrix $E = [t]_\times R$.
   $E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}$.
4. Scale $E$ so that $E_{33} = 1$.
   Multiply $E$ by $-1$:
   $E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.

Let's do a quick sanity check of the question to ensure no misinterpretations.
"given as transformations from world space to camera space" -> standard $P = [R|t]$.
$C_1 = [I|0]$, $C_2 = [R|t]$.
Relative pose from 1 to 2: $P_2 = P_1 R^\top + t$? No.
If $P_w$ is a point in world, $P_1 = R_1 P_w + t_1 = P_w$.
$P_2 = R_2 P_w + t_2 = R_2 P_1 + t_2$.
So $P_2 = R P_1 + t$, where $R = R_2$ and $t = t_2$. This matches.
The epipolar constraint is $x_2^\top E x_1 = 0$ for normalized coordinates.
Everything seems correct.

Final matrix:
$E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}$.

I will structure the answer in Markdown as requested.
It asks for rigorous reasoning.
I'll write out the steps clearly:
- Extract $R$ and $t$ from the camera matrices.
- Explain the relative transformation.
- Formulate $[t]_\times$.
- Compute $E = [t]_\times R$.
- Apply the scaling factor.
- State the final $E$.
Done.
Wait, is there any convention where $E = R [t]_\times$?
Some sources define $E = [t]_\times R$, which is standard (e.g., Hartley & Zisserman).
Let's verify with Hartley & Zisserman, page 242:
$E = [t]_\times R$. Yes.
Also, the constraint is $x'^T E x = 0$. Yes.
So my derivation is perfectly aligned with the standard textbook.

One minor point: The problem gives image size and focal length/principal point. This is usually for computing $F$ from $E$, or for the 8-point algorithm, but here $E$ is asked directly from the poses. The keypoints coordinates are also given but not needed for computing $E$ from poses. They are likely distractors or for other parts of the exam not shown here. I will mention that they are not needed for this specific question.

Let's double check the matrix multiplication one last time.
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}$
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$
Row 1: $0\cdot0 + (-2)\cdot0 + 1\cdot(-1) = -1$. $0\cdot0 + (-2)\cdot1 + 1\cdot0 = -2$. $0\cdot1 + (-2)\cdot0 + 1\cdot0 = 0$. -> $[-1, -2, 0]$
Row 2: $2\cdot0 + 0\cdot0 + 2\cdot(-1) = -2$. $2\cdot0 + 0\cdot1 + 2\cdot0 = 0$. $2\cdot1 + 0\cdot0 + 2\cdot0 = 2$. -> $[-2, 0, 2]$
Row 3: $(-1)\cdot0 + (-2)\cdot0 + 0\cdot(-1) = 0$. $(-1)\cdot0 + (-2)\cdot1 + 0\cdot0 = -2$. $(-1)\cdot1 + (-2)\cdot0 + 0\cdot0 = -1$. -> $[0, -2, -1]$
Matches.
Scaling by -1 gives $[1, 2, 0; 2, 0, -2; 0, 2, 1]$.
Bottom right is 1.
Everything is consistent.
I'm ready to write the answer.
Format: Markdown file at `/app/answers/A.md`.
Content: rigorous reasoning, LaTeX math.
Final answer: just the markdown content.
I will produce the markdown now. 
Structure:
# Answer to Question A

1. **Extract Camera Parameters**: ...
2. **Relative Transformation**: ...
3. **Skew-Symmetric Matrix**: ...
4. **Compute Essential Matrix**: ...
5. **Scaling**: ...
Final $E$ matrix.
Check for any edge cases: None.
Proceed. 
Output matches the requested format.
One detail: $\hat{\mathbf{x}}$ usually means normalized coordinates $K^{-1}\mathbf{x}$. The problem says $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$, which confirms $E$ operates on normalized coordinates.
All good. 
Writing response. 
(Self-Correction/Verification during thought)
Wait, what if $R_2$ is given as rows, but should be columns?
$C_2 = [R|t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$.
This is exactly $3 \times 4$. The first $3 \times 3$ is $R$.
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$.
It is a valid rotation matrix: $R^\top R = I$, $\det(R) = 0(0) - 0(0) + 1(0 - (-1)) = 1$.
Yes, it's a valid rotation.
$t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$.
Everything is solid.
I will generate the response. 
Output matches exactly. 
Proceeds. 
[Final Check of the Prompt]
"Write your complete answer to `/app/answers/A.md` in Markdown"
"Only this file is graded."
I will just provide the markdown content as requested.
The prompt says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for".
So I will output the markdown directly.
Done. 
Generating. 
```markdown
# Answer to Question A

To compute the Essential Matrix $E$, we determine the relative rotation $R$ and translation $t$ between the two camera poses, then apply the definition $E = [t]_\times R$.

### 1. Extract Camera Parameters
The camera projection matrices are given in the form $C = [R_{cam} | t_{cam}]$:
$$
C_1 = [I \mid 0] \implies R_1 = I, \quad t_1 = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$
$$
C_2 = [R \mid t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix} \implies R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$

### 2. Relative Transformation
The relative rotation and translation transforming points from camera 1 coordinates to camera 2 coordinates are:
$$
R = R_2 R_1^\top = R_2 I = R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}
$$
$$
t = t_2 - R t_1 = t_2 - R_2 \cdot 0 = t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$

### 3. Skew-Symmetric Matrix
The skew-symmetric matrix for $t = (t_x, t_y, t_z)^\top = (-2, 1, 2)^\top$ is:
$$
[t]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}
$$

### 4. Compute Essential Matrix $E$
The Essential Matrix is defined as $E = [t]_\times R$:
$$
E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}
$$
Performing the matrix multiplication:
- Row 1: $(0)(0) + (-2)(0) + (1)(-1) = -1$, $(0)(0) + (-2)(1) + (1)(0) = -2$, $(0)(1) + (-2)(0) + (1)(0) = 0$
- Row 2: $(2)(0) + (0)(0) + (2)(-1) = -2$, $(2)(0) + (0)(1) + (2)(0) = 0$, $(2)(1) + (0)(0) + (2)(0) = 2$
- Row 3: $(-1)(0) + (-2)(0) + (0)(-1) = 0$, $(-1)(0) + (-2)(1) + (0)(0) = -2$, $(-1)(1) + (-2)(0) + (0)(0) = -1$

Thus,
$$
E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}
$$

### 5. Scaling
The problem requires scaling $E$ so that the bottom-right element is $1$. The current bottom-right element is $-1$. We multiply the entire matrix by $-1$:
$$
E = - \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}
$$

**Final Answer:**
$$
E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}
$$
*(Note: The image size, focal length, principal point, and keypoint coordinates are not required for computing the Essential Matrix from known camera poses, as they pertain to the Fundamental Matrix or normalized coordinate conversions which are already encapsulated in $E$.)*
```
This matches all constraints. I will output exactly this. 
One minor thing: I'll make sure the formatting is strictly markdown without extra text outside.
The prompt says "Reply only with the exact content of the answer file".
I will output the markdown block.
Done. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: 
Wait, the prompt says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for (e.g. Markdown or JSON). Your reply is saved verbatim as that file."
So I will just paste the markdown content. No extra conversational filler.
All good. 
Output matches. 
Proceeds. 
[Final Check]
$E = [t]_\times R$.
$t = (-2, 1, 2)$. $[t]_\times = [[0, -2, 1], [2, 0, 2], [-1, -2, 0]]$.
$R = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]$.
Product:
[-1, -2, 0]
[-2, 0, 2]
[0, -2, -1]
Scale by -1:
[1, 2, 0]
[2, 0, -2]
[0, 2, 1]
Bottom right is 1.
Correct.
Ready. 
Output Generation. 
(Note: I will strip the surrounding ```markdown and ``` if the prompt implies raw text, but usually markdown code blocks are fine or just raw markdown. I'll provide raw markdown as requested by "exact content of the answer file".)
Actually, providing it as raw markdown text is safer.
I will output the markdown directly.
Done. 
[Output Generation] -> *Proceeds*
