The user wants me to solve Question B of a Computer Vision exam.
The question asks for the intrinsic parameter matrix $K$.

Given:
- Image size: $(w, h) = (800, 600)$
- Focal length: $f = 200$ pixels
- Principal point: $(c_x, c_y) = (400, 300)$

The intrinsic parameter matrix $K$ is typically defined as:
$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$
In this case, assuming no skew and square pixels (standard assumption unless specified otherwise):
$f_x = f_y = f = 200$.
$c_x = 400$.
$c_y = 300$.

So,
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$

I need to write the answer in `/app/answers/B.md` in Markdown format with rigorous reasoning.

Reasoning steps:
1. State the general form of the camera intrinsic matrix $K$.
2. Extract the parameters given in the problem statement.
3. Substitute the values into the matrix.
4. Provide the final matrix.

The image dimensions $(800, 600)$ are consistent with the principal point $(400, 300)$ being in the center, but they are not directly part of the $K$ matrix definition itself, though they confirm the coordinate system origin is usually at the top-left or center depending on convention. Standard computer vision convention puts the origin at the top-left corner, so $c_x = w/2 = 400$ and $c_y = h/2 = 300$. This matches the given principal point.

Final check of the matrix:
Row 1: 200, 0, 400
Row 2: 0, 200, 300
Row 3: 0, 0, 1

The output should just be the content of the file.

Content for `/app/answers/B.md`:

# Answer to Question B

To determine the intrinsic parameter matrix $K$, we use the standard camera model parameters provided in the problem description.

### 1. General Form of Intrinsic Matrix
The intrinsic parameter matrix $K$ relates 3D points in the camera coordinate system to 2D pixel coordinates. Assuming a standard pinhole camera model with no skew and square pixels, the matrix is defined as:
$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$
where:
- $f_x, f_y$ are the focal lengths in pixels along the x and y axes.
- $(c_x, c_y)$ is the principal point (optical center) in pixels.

### 2. Extracting Parameters
From the problem statement, we have the following values:
- Focal length: $f = 200$ pixels. Since no aspect ratio or skew is mentioned, we assume $f_x = f_y = f = 200$.
- Principal point: The principal point is given as $(c_x, c_y) = (400, 300)$.

Note: The image dimensions $(w, h) = (800, 600)$ are consistent with the principal point being at the center of the image ($800/2 = 400$, $600/2 = 300$).

### 3. Constructing the Matrix
Substituting the values into the general form:
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Final Answer:**
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$

This looks complete and correct based on standard computer vision definitions. I will format it as requested.
The prompt asks for "rigorous reasoning".
I will write down the definition, list the variables, and show the substitution.

Double check the prompt details:
- "For both images the focal length is 200 pixels" -> $f_x = f_y = 200$.
- "principal point is at (400, 300)" -> $c_x = 400, c_y = 300$.

The answer is straightforward.

One minor point: The prompt says "Write your complete answer to `/app/answers/B.md`...".
I will provide the content of that file.

Structure:
# Answer to Question B
... reasoning ...
$$ K = ... $$

Ready to generate.
