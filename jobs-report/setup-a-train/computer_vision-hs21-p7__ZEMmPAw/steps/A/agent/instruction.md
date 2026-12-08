You are taking a written university "Computer Vision" exam.

# Topic: Epipolar Geometry (20 points)

## Problem context

You have two images $I_1$, $I_2$ of the same scene with camera poses $C_1$, $C_2$, respectively. The images contain two corresponding keypoints $\mathbf{x}_1 = (400, 200)^\top$ (in $I_1$) and $\mathbf{x}_2 = (480, 260)^\top$ (in $I_2$).

$C_1 = [I|0] = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}$

$C_2 = [R|t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$

(given as transformations from world space to camera space)
The images are of size $(w, h) = (800, 600)$. For both images the focal length is 200 pixels and the principal point is at $(400, 300)$.

## Question A (5 points)

Compute the Essential Matrix $E$ so that, for a perfect correspondence ($\hat{\mathbf{x}}_1$, $\hat{\mathbf{x}}_2$), $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$. Scale your solution so that the value in the bottom right corner is 1.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
