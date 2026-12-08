The user wants me to solve Question C from the Computer Vision exam.

**Question C:**
- Input image $I$ is a $4 \times 4$ matrix:
  $$I = \begin{bmatrix} 1 & 5 & 3 & 2 \\ 9 & 0 & 1 & 4 \\ 5 & 1 & 7 & 3 \\ 3 & 4 & 3 & 2 \end{bmatrix}$$
- Operation: Max Pooling
- Stride: 2
- Kernel size: $2 \times 2$
- Padding: None (0)

**Goal:** Calculate the output of the max pooling layer.

**Steps:**
1.  Understand the sliding window mechanism.
    - The kernel moves across the input image with a step size equal to the stride.
    - For each position, it selects the maximum value within the $2 \times 2$ window.
2.  Determine the output dimensions.
    - Input size $H_{in} = 4, W_{in} = 4$.
    - Kernel size $k_h = 2, k_w = 2$.
    - Stride $s_h = 2, s_w = 2$.
    - Padding $p_h = 0, p_w = 0$.
    - Output height $H_{out} = \lfloor \frac{H_{in} + 2p_h - k_h}{s_h} + 1 \rfloor = \lfloor \frac{4 - 2}{2} + 1 \rfloor = \lfloor 1 + 1 \rfloor = 2$.
    - Output width $W_{out} = \lfloor \frac{W_{in} + 2p_w - k_w}{s_w} + 1 \rfloor = \lfloor \frac{4 - 2}{2} + 1 \rfloor = \lfloor 1 + 1 \rfloor = 2$.
    - So the output is a $2 \times 2$ matrix.

3.  Calculate values for each output element.
    - Let the output matrix be $O$. $O_{i,j}$ corresponds to the window starting at $(i \times s_h, j \times s_w)$.
    - Indices are 0-based.

    - **Output element $(0,0)$:**
        - Window covers rows 0-1 and columns 0-1.
        - Submatrix: $\begin{bmatrix} 1 & 5 \\ 9 & 0 \end{bmatrix}$.
        - Max value: $\max(1, 5, 9, 0) = 9$.

    - **Output element $(0,1)$:**
        - Window covers rows 0-1 and columns 2-3 (since stride is 2).
        - Submatrix: $\begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}$.
        - Max value: $\max(3, 2, 1, 4) = 4$.

    - **Output element $(1,0)$:**
        - Window covers rows 2-3 and columns 0-1.
        - Submatrix: $\begin{bmatrix} 5 & 1 \\ 3 & 4 \end{bmatrix}$.
        - Max value: $\max(5, 1, 3, 4) = 5$.

    - **Output element $(1,1)$:**
        - Window covers rows 2-3 and columns 2-3.
        - Submatrix: $\begin{bmatrix} 7 & 3 \\ 3 & 2 \end{bmatrix}$.
        - Max value: $\max(7, 3, 3, 2) = 7$.

4.  Construct the final output matrix.
    $$O = \begin{bmatrix} 9 & 4 \\ 5 & 7 \end{bmatrix}$$

5.  Format the answer as requested.
    - File path: `/app/answers/C.md`
    - Markdown format.
    - Rigorous reasoning: Explain the sliding window, the regions covered, and the max operation.

**Drafting the response:**
- State the formula for output dimensions to justify the $2 \times 2$ size.
- List the four regions (windows) of the input image.
- Calculate the max for each region.
- Present the final matrix.

Let's double check the values.
Input:
Row 0: 1 5 3 2
Row 1: 9 0 1 4
Row 2: 5 1 7 3
Row 3: 3 4 3 2

Top-Left (0:2, 0:2):
[[1, 5],
 [9, 0]]
Max is 9. Correct.

Top-Right (0:2, 2:4):
[[3, 2],
 [1, 4]]
Max is 4. Correct.

Bottom-Left (2:4, 0:2):
[[5, 1],
 [3, 4]]
Max is 5. Correct.

Bottom-Right (2:4, 2:4):
[[7, 3],
 [3, 2]]
Max is 7. Correct.

Result: [[9, 4], [5, 7]].

The reasoning is sound. I will write it out clearly.
