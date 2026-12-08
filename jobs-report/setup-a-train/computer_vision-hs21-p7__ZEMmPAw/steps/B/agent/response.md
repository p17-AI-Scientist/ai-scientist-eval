

# Answer to Question B

To determine the intrinsic parameter matrix $K$, we utilize the standard camera calibration parameters provided in the problem description.

### 1. General Form of the Intrinsic Matrix
The intrinsic parameter matrix $K$ maps normalized camera coordinates to pixel coordinates. For a standard pinhole camera model with no skew and square pixels, the matrix is defined as:
$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$
where:
- $f_x$ and $f_y$ are the focal lengths in pixels along the horizontal ($x$) and vertical ($y$) axes, respectively.
- $(c_x, c_y)$ are the coordinates of the principal point (the intersection of the optical axis with the image plane) in pixels.

### 2. Extracting Parameters
From the problem statement, we have the following specifications:
- **Focal Length:** The focal length is given as $f = 200$ pixels. Assuming an isotropic sensor (square pixels) and zero skew, we set:
  $$ f_x = f_y = 200 $$
- **Principal Point:** The principal point is explicitly given as $(400, 300)$. Thus:
  $$ c_x = 400, \quad c_y = 300 $$

Note: The image dimensions $(w, h) = (800, 600)$ are consistent with these parameters, as the principal point $(400, 300)$ corresponds to the center of the image $(w/2, h/2)$.

### 3. Constructing the Matrix
Substituting the values into the general form yields:
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Final Answer:**
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$