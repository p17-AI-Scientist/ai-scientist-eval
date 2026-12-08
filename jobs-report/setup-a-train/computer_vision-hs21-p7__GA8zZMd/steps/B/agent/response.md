

The intrinsic parameter matrix $K$ maps points from the camera's normalized image plane (metric coordinates) to the image plane (pixel coordinates). The general form of the intrinsic matrix is given by:

$$
K = \begin{bmatrix}
f_x & s & c_x \\
0 & f_y & c_y \\
0 & 0 & 1
\end{bmatrix}
$$

From the problem description, we have the following parameters:
1.  **Focal Length:** The focal length is $f = 200$ pixels. Assuming square pixels, we set $f_x = f_y = 200$.
2.  **Principal Point:** The principal point is given as $(400, 300)$. Thus, $c_x = 400$ and $c_y = 300$.
3.  **Skew:** The skew parameter $s$ is assumed to be $0$ as it is not specified.

Substituting these values into the general form, we obtain:

$$
K = \begin{bmatrix}
200 & 0 & 400 \\
0 & 200 & 300 \\
0 & 0 & 1
\end{bmatrix}
$$