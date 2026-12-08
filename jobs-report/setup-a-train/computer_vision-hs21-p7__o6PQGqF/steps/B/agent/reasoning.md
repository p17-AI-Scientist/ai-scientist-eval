The user wants me to solve Question B of a Computer Vision exam.
The topic is Epipolar Geometry.
The context provides:
- Image size: $800 \times 600$
- Focal length: $f = 200$ pixels for both images
- Principal point: $(400, 300)$ for both images.

I need to write down the intrinsic parameter matrix $K$.
Usually, $K$ is defined as:
$$ K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} $$
where:
- $f_x, f_y$ are focal lengths in pixels. Here $f_x = f_y = f = 200$.
- $s$ is the skew parameter. Usually assumed to be $0$ unless specified otherwise.
- $c_x, c_y$ are the coordinates of the principal point. Here $c_x = 400, c_y = 300$.

So, $K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.

I need to output this in `/app/answers/B.md`.
The format should be Markdown with LaTeX math.
I should explain the reasoning briefly.

Structure:
- State the formula for $K$.
- Identify values from the problem description.
- Substitute values.
- Provide the final matrix.

Let's double check the values.
Focal length is 200 pixels.
Principal point is (400, 300).
Image size is given but usually only relevant for checking bounds or if $c_x, c_y$ were derived from image size (e.g. center of image), but here they are explicitly given.
So $c_x = 400, c_y = 300$.
$f_x = 200, f_y = 200$.
Skew $s = 0$.

Matrix:
Row 1: 200, 0, 400
Row 2: 0, 200, 300
Row 3: 0, 0, 1

Everything seems straightforward.

I will write the solution now.
