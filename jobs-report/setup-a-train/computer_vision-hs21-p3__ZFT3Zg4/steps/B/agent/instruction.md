## Question B (5 points)

Based on the previous question, write down the main steps of the adaptive RANSAC algorithm that determines online the required number of iterations based on the best inlier ratio $e$ found so far.
Hint: The inlier ratio $e$ is no longer known, to start with, we can simply initialize it as 0. The probability $p$ and size of random subset $N$ are the same as previous question. $k$ is the number of the current iteration. Based on the previous question we compute online $K$ to represent the maximum number of iterations such that with probability at least $p$, there exist outlier(s) in each random subset with size $N$ sampled so far.
1. Let $K = \infty$, $e = 0$, and $k = 0$.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
