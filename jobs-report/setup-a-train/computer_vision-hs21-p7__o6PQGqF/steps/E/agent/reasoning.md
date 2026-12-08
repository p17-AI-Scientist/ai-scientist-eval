The problem asks for the residual of the Fundamental Matrix constraint for a given correspondence $(\mathbf{x}_1, \mathbf{x}_2)$.
The fundamental matrix constraint is $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$.
The hint says "You don't need to explicitly assemble the Fundamental Matrix."
We know $F = K^{-\top} E K^{-1}$.
So $\mathbf{x}_2^\top F \mathbf{x}_1 = \mathbf{x}_2^\top K^{-\top} E K^{-1} \mathbf{x}_1 = (K^{-1} \mathbf{x}_2)^\top E (K^{-1} \mathbf{x}_1)$.
Let $\mathbf{u}_1 = K^{-1} \mathbf{x}_1$ and $\mathbf{u}_2 = K^{-1} \mathbf{x}_2$ be the normalized coordinates of the keypoints.
Then the residual is $\mathbf{u}_2^\top E \mathbf{u}_1$.

Given:
$\mathbf{x}_1 = (400, 200, 1)^\top$ (in homogeneous pixel coordinates)
$\mathbf{x}_2 = (480, 260, 1)^\top$
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$

Compute $\mathbf{u}_1 = K^{-1} \mathbf{x}_1$:
$\mathbf{u}_1 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}^{-1} \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix}$
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$
$\mathbf{u}_1 = \begin{bmatrix} 400/200 - 2 \\ 200/200 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}$

Compute $\mathbf{u}_2 = K^{-1} \mathbf{x}_2$:
$\mathbf{u}_2 = \begin{bmatrix} 480/200 - 2 \\ 260/200 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}$

Now compute the residual $r = \mathbf{u}_2^\top E \mathbf{u}_1$.
We found $E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix}$ in part A.
First compute $E \mathbf{u}_1$:
$E \mathbf{u}_1 = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 2 \end{bmatrix}$
Wait, let's check:
Row 1: $1(0) + 2(-0.5) + 0(1) = -1$
Row 2: $-2(0) + 0(-0.5) - 2(1) = -2$
Row 3: $0(0) - 2(-0.5) + 1(1) = 2$
Correct.

Now compute $\mathbf{u}_2^\top (E \mathbf{u}_1)$:
$\mathbf{u}_2^\top = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix}$
$r = 0.4(-1) + (-0.2)(-2) + 1(2) = -0.4 + 0.4 + 2 = 2$.

The residual is 2.

Wait, is the residual defined as the absolute value or just the value? Usually it's $\mathbf{x}_2^\top F \mathbf{x}_1$. Sometimes it's the distance to the epipolar line, but the hint says "residual of the Fundamental Matrix constraint", which is the algebraic residual $\mathbf{x}_2^\top F \mathbf{x}_1$. I will provide the algebraic residual and mention it.

Let me double check the calculations.
$K = [[200, 0, 400], [0, 200, 300], [0, 0, 1]]$
$\mathbf{x}_1 = [400, 200, 1]^\top$
$\mathbf{u}_1 = K^{-1} \mathbf{x}_1 = [ (400-400)/200, (200-300)/200, 1 ]^\top = [0, -0.5, 1]^\top$. Correct.
$\mathbf{x}_2 = [480, 260, 1]^\top$
$\mathbf{u}_2 = K^{-1} \mathbf{x}_2 = [ (480-400)/200, (260-300)/200, 1 ]^\top = [0.4, -0.2, 1]^\top$. Correct.

$E = [[1, 2, 0], [-2, 0, -2], [0, -2, 1]]$
$E \mathbf{u}_1 = [ -1, -2, 2 ]^\top$. Correct.
$\mathbf{u}_2^\top (E \mathbf{u}_1) = 0.4(-1) + (-0.2)(-2) + 1(2) = -0.4 + 0.4 + 2 = 2$. Correct.

The residual is 2.

Let's write down the steps clearly.
1. Explain that the Fundamental Matrix constraint is $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$.
2. Use the relation $F = K^{-\top} E K^{-1}$ to rewrite the constraint in normalized coordinates: $\mathbf{u}_2^\top E \mathbf{u}_1 = 0$, where $\mathbf{u}_i = K^{-1} \mathbf{x}_i$.
3. Compute $\mathbf{u}_1$ and $\mathbf{u}_2$.
4. Compute the product $\mathbf{u}_2^\top E \mathbf{u}_1$.
5. State the final residual value.

Check if there's any ambiguity in "residual". Sometimes it means the geometric distance, but "algebraic residual" is standard for this phrasing, especially with the hint "You don't need to explicitly assemble the Fundamental Matrix", which strongly points to using normalized coordinates directly with $E$.
I'll stick with the algebraic residual = 2.

Wait, should I normalize the coordinates to Euclidean 2D points (drop the 3rd coordinate which is 1)?
$\mathbf{u}_1 = (0, -0.5)^\top$, $\mathbf{u}_2 = (0.4, -0.2)^\top$.
The epipolar constraint in normalized coordinates for Euclidean points $\mathbf{u}$ is $\mathbf{u}_2^\top [t]_\times R \mathbf{u}_1 = 0$.
Let's verify this gives the same result.
$[t]_\times R \mathbf{u}_1 = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & -2 \\ -1 & 2 & 0 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 2 \end{bmatrix}$ (homogeneous).
Dot product with $\mathbf{u}_2 = (0.4, -0.2, 1)$: $0.4(-1) + (-0.2)(-2) + 1(2) = 2$.
Yes, it's consistent.

I will formulate the answer clearly.
Structure:
- State the constraint and the hint's implication (using normalized coordinates).
- Show the transformation from pixel to normalized coordinates.
- Compute the normalized points.
- Compute the residual using the Essential Matrix $E$ from part A.
- Conclude with the value.
All steps are verified.
One minor point: sometimes residual is defined as $|\mathbf{x}_2^\top F \mathbf{x}_1|$. I'll just give the signed value and mention the absolute value if needed, but 2 is fine.
Let's draft the response. 
I will write it out carefully.
$\mathbf{x}_1 = [400, 200, 1]^\top$
$\mathbf{x}_2 = [480, 260, 1]^\top$
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$
$\mathbf{u}_1 = [0, -0.5, 1]^\top$
$\mathbf{u}_2 = [0.4, -0.2, 1]^\top$
$E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix}$
$\mathbf{u}_2^\top E \mathbf{u}_1 = 2$.
Everything is solid.
Proceed. 
I'll format it as requested.
One thing: the problem says $\mathbf{x}_1 = (400, 200)^\top$. In computer vision, points are usually given in homogeneous coordinates $(x, y, 1)^\top$ when computing matrix constraints. I will explicitly state this assumption, which is standard.
Final check of the question: "Compute the residual of the Fundamental Matrix constraint for the correspondence ($\mathbf{x}_1$, $\mathbf{x}_2$)."
Yes.
Output matches.
Done. 
Let's generate the response. 
Self-Correction/Verification during thought: 
Wait, is $E$ from part A correct? 
$E = [t]_\times R$. 
$t = (-2, 1, 2)^\top$. 
$[t]_\times = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & -2 \\ -1 & 2 & 0 \end{bmatrix}$. 
$R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$. 
$[t]_\times R = \begin{bmatrix} -1 & -2 & 0 \\ 2 & 0 & 2 \\ 0 & 2 & -1 \end{bmatrix}$. 
Scaled by -1 to make bottom right 1: $E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix}$. 
Correct.
$\mathbf{u}_1 = (0, -0.5, 1)$. 
$\mathbf{u}_2 = (0.4, -0.2, 1)$. 
$E \mathbf{u}_1 = (1\cdot 0 + 2\cdot (-0.5) + 0\cdot 1, -2\cdot 0 + 0\cdot (-0.5) - 2\cdot 1, 0\cdot 0 - 2\cdot (-0.5) + 1\cdot 1) = (-1, -2, 2)$. 
$\mathbf{u}_2^\top (-1, -2, 2) = 0.4(-1) + (-0.2)(-2) + 1(2) = -0.4 + 0.4 + 2 = 2$. 
All correct.
The answer is 2.
I will write it out clearly. 
Format: Markdown.
Ready. 
Output Generation. 
[Done] 
(Self-Correction/Note during drafting: I should make sure to explicitly write $\mathbf{x}_i$ as homogeneous vectors $[x, y, 1]^\top$ when applying $K^{-1}$, as is standard. I will state this clearly.)
All good. 
Proceeds. 
Output matches the response. 
[Final Check of the Prompt] "Compute the residual of the Fundamental Matrix constraint for the correspondence ($\mathbf{x}_1$, $\mathbf{x}_2$). Hint: You don't need to explicitly assemble the Fundamental Matrix."
Matches perfectly.
Result: 2.
I will produce the answer now. 
[Output Generation] -> *Proceeds*
