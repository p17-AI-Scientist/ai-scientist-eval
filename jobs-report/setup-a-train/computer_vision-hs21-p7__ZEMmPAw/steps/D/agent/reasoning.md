The problem asks for the projection matrices for the two images.
The projection matrices are given by $P_1 = K_1 [R_1 | t_1]$ and $P_2 = K_2 [R_2 | t_2]$.
From Question A and B, we have:
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$
$R_1 = I = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $t_1 = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$
$R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$, $t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}$

So,
$P_1 = K [I | 0] = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}$

$P_2 = K [R_2 | t_2] = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$
Let's compute $P_2$:
Row 1:
$200(0) + 0(0) + 400(-1) = -400$
$200(0) + 0(1) + 400(0) = 0$
$200(1) + 0(0) + 400(0) = 200$
$200(-2) + 0(1) + 400(2) = -400 + 800 = 400$

Row 2:
$0(0) + 200(0) + 300(-1) = -300$
$0(0) + 200(1) + 300(0) = 200$
$0(1) + 200(0) + 300(0) = 0$
$0(-2) + 200(1) + 300(2) = 200 + 600 = 800$

Row 3:
$0(0) + 0(0) + 1(-1) = -1$
$0(0) + 0(1) + 1(0) = 0$
$0(1) + 0(0) + 1(0) = 0$
$0(-2) + 0(1) + 1(2) = 2$

So $P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}$

Let's double check the multiplication for $P_2$:
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$
$[R_2 | t_2] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$

$P_2[0,0] = 200*0 + 0*0 + 400*(-1) = -400$
$P_2[0,1] = 200*0 + 0*1 + 400*0 = 0$
$P_2[0,2] = 200*1 + 0*0 + 400*0 = 200$
$P_2[0,3] = 200*(-2) + 0*1 + 400*2 = -400 + 800 = 400$

$P_2[1,0] = 0*0 + 200*0 + 300*(-1) = -300$
$P_2[1,1] = 0*0 + 200*1 + 300*0 = 200$
$P_2[1,2] = 0*1 + 200*0 + 300*0 = 0$
$P_2[1,3] = 0*(-2) + 200*1 + 300*2 = 200 + 600 = 800$

$P_2[2,0] = 0*0 + 0*0 + 1*(-1) = -1$
$P_2[2,1] = 0*0 + 0*1 + 1*0 = 0$
$P_2[2,2] = 0*1 + 0*0 + 1*0 = 0$
$P_2[2,3] = 0*(-2) + 0*1 + 1*2 = 2$

Matches exactly.

Wait, is $C_1$ given as $[I|0]$ meaning camera 1 pose? Yes.
And $C_2 = [R|t]$ meaning camera 2 pose.
Projection matrix $P = K [R | t]$.
So $P_1 = K [I | 0]$.
$P_2 = K [R_2 | t_2]$.

Let's write it down clearly.
I will structure the answer as requested.
Provide rigorous reasoning.
Mention $P = K[R|t]$.
Compute $P_1$.
Compute $P_2$.
State final matrices.
Everything looks solid.
Done. 
One minor point: sometimes projection matrices are written with homogeneous scale, but standard form is fine.
The question says "Write down the projection matrices for the two images."
I'll present $P_1$ and $P_2$.
Check dimensions: $3 \times 4$. Correct.
Check multiplication again:
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$
$[I|0] = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}$
$P_1 = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}$

$[R_2|t_2] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$
$P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}$

All good.
I will formulate the response. 
Format: Markdown, LaTeX math.
Reasoning: define projection matrix, plug in K and poses, compute.
Ready. 
Output matches request.
Proceeds. 
[Self-Correction/Verification during thought]
Is there any ambiguity about $C_1$ and $C_2$ being world-to-camera or camera-to-world?
The prompt says: "(given as transformations from world space to camera space)". This means they are the extrinsic parameters $[R|t]$ in the projection equation $P = K[R|t]$. So my interpretation is correct.
The matrices are $3 \times 4$.
The computation is straightforward.
No issues found.
Proceed. 
Output Generation. 
```markdown
# Answer to Question D

## Projection Matrix Definition
The projection matrix $P$ for a camera with intrinsic parameters $K$ and extrinsic parameters $[R \mid t]$ (mapping world coordinates to camera coordinates) is given by the product:
$$
P = K [R \mid t]
$$
where $K$ is the $3 \times 3$ intrinsic matrix, $R$ is a $3 \times 3$ rotation matrix, and $t$ is a $3 \times 1$ translation vector.

## Camera 1 Projection Matrix $P_1$
From the problem statement, Camera 1 has pose $C_1 = [I \mid 0]$. Thus, $R_1 = I$ and $t_1 = \mathbf{0}$. Using the intrinsic matrix $K$ from Question B:
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$
Multiplying $K$ by $[R_1 \mid t_1]$:
$$
P_1 = K [I \mid 0] = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}
$$

## Camera 2 Projection Matrix $P_2$
Camera 2 has pose $C_2 = [R_2 \mid t_2]$ with:
$$
R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$
Computing $P_2 = K [R_2 \mid t_2]$:
$$
P_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$
Performing the matrix multiplication row by column:
- **Row 1:** $[200(0) + 0(0) + 400(-1), \; 200(0) + 0(1) + 400(0), \; 200(1) + 0(0) + 400(0), \; 200(-2) + 0(1) + 400(2)] = [-400, 0, 200, 400]$
- **Row 2:** $[0(0) + 200(0) + 300(-1), \; 0(0) + 200(1) + 300(0), \; 0(1) + 200(0) + 300(0), \; 0(-2) + 200(1) + 300(2)] = [-300, 200, 0, 800]$
- **Row 3:** $[0(0) + 0(0) + 1(-1), \; 0(0) + 0(1) + 1(0), \; 0(1) + 0(0) + 1(0), \; 0(-2) + 0(1) + 1(2)] = [-1, 0, 0, 2]$

Thus:
$$
P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$

**Final Answer:**
$$
P_1 = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \quad P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$
```
Everything looks correct and follows the prompt instructions. Output matches exactly. Proceeds. 
(Self-Correction/Note during generation prep)
I should ensure the formatting strictly matches the request. The request says "Write your complete answer to `/app/answers/D.md` in Markdown... Give rigorous reasoning... Only this file is graded."
I will output just the markdown content as requested.
All steps verified.
Done. 
Output Generation. 
[Proceeds]
