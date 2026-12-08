

**Output Calculation:**

Given the input image $I \in \mathbb{R}^{4 \times 4}$:
$$
I = \begin{bmatrix}
1 & 5 & 3 & 2 \\
9 & 0 & 1 & 4 \\
5 & 1 & 7 & 3 \\
3 & 4 & 3 & 2
\end{bmatrix}
$$

We apply a max pooling layer with kernel size $k=2$, stride $s=2$, and padding $p=0$. 

**1. Output Dimensions:**
The spatial dimensions of the output feature map are determined by the pooling formula:
$$ O_{H} = \left\lfloor \frac{H - k + 2p}{s} \right\rfloor + 1 = \left\lfloor \frac{4 - 2}{2} \right\rfloor + 1 = 2 $$
$$ O_{W} = \left\lfloor \frac{W - k + 2p}{s} \right\rfloor + 1 = \left\lfloor \frac{4 - 2}{2} \right\rfloor + 1 = 2 $$
Thus, the output will be a $2 \times 2$ matrix.

**2. Window Operations:**
Max pooling extracts the maximum value from each non-overlapping $2 \times 2$ window as the sliding window traverses the image with a step size of 2.

*   **Top-Left Window (Rows 0–1, Cols 0–1):**
    $$ \begin{bmatrix} 1 & 5 \\ 9 & 0 \end{bmatrix} \quad \Rightarrow \quad \max(1, 5, 9, 0) = 9 $$

*   **Top-Right Window (Rows 0–1, Cols 2–3):**
    $$ \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix} \quad \Rightarrow \quad \max(3, 2, 1, 4) = 4 $$

*   **Bottom-Left Window (Rows 2–3, Cols 0–1):**
    $$ \begin{bmatrix} 5 & 1 \\ 3 & 4 \end{bmatrix} \quad \Rightarrow \quad \max(5, 1, 3, 4) = 5 $$

*   **Bottom-Right Window (Rows 2–3, Cols 2–3):**
    $$ \begin{bmatrix} 7 & 3 \\ 3 & 2 \end{bmatrix} \quad \Rightarrow \quad \max(7, 3, 3, 2) = 7 $$

**3. Final Output:**
Arranging the computed maximum values into their corresponding spatial positions yields the output feature map:
$$
\text{Output} = \begin{bmatrix}
9 & 4 \\
5 & 7
\end{bmatrix}
$$