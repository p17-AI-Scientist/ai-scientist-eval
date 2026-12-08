

The intrinsic parameter matrix $K$ maps 3D points in camera coordinates to 2D pixel coordinates. It is generally defined as:
$$ K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} $$
where:
- $f_x$ and $f_y$ are the focal lengths in pixels along the x and y axes.
- $s$ is the skew coefficient (assumed to be $0$ unless specified otherwise).
- $(c_x, c_y)$ is the principal point in pixels.

From the problem description, we are given:
- Focal length: $f = 200$ pixels. Assuming square pixels, $f_x = f_y = 200$.
- Principal point: $(400, 300)$, so $c_x = 400$ and $c_y = 300$.
- Skew: Not specified, so $s = 0$.

Substituting these values into the matrix:
$$ K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} $$

**Final Answer:**
$$ K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} $$