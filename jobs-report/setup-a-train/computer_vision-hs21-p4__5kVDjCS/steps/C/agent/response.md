

### Main Benefit of Image Pair Rectification

The main benefit of stereo image pair rectification is the **reduction of the correspondence search problem from 2D to 1D**.

In a general stereo setup without rectification, the epipolar lines in the two images are slanted and not aligned. To find the matching pixel for a point $x$ in the left image, one must search along a corresponding epipolar line $l'$ in the right image (defined by $l' = Fx$, where $F$ is the fundamental matrix). This requires a 2D search over the image domain, which is computationally expensive and algorithmically complex.

Rectification applies a projective transformation to both images such that the epipolar lines become **horizontal and collinear**. Specifically, for every pixel $(u, v)$ in the rectified left image, its corresponding pixel in the rectified right image is guaranteed to lie on the same horizontal scanline $v$. This reduces the search space to a 1D line segment, significantly decreasing computational complexity and simplifying the implementation of matching algorithms (e.g., semi-global matching, block matching).

### Procedure for Rectification

Rectification is performed by computing and applying projective transformations (homographies) to the original images. The rigorous steps are as follows:

1.  **Camera Calibration:**
    Obtain the intrinsic parameter matrices $K_L$ and $K_R$ for the left and right cameras, and the relative extrinsic parameters: the rotation matrix $R$ and translation vector $t$ (baseline) that define the pose of the right camera relative to the left camera.

2.  **Compute New Camera Orientations:**
    Determine new rotation matrices $R_L$ and $R_R$ for the left and right cameras such that the new epipolar plane is horizontal.
    *   **Geometric Goal:** We want to rotate the cameras so that the baseline connecting the two optical centers lies along the x-axis of the new coordinate system, and the optical axes are parallel to each other.
    *   **Computation:** A standard approach is to define a new coordinate system where the origin is the midpoint of the baseline, the x-axis points from left to right along the baseline, and the z-axis is orthogonal to the baseline. $R_L$ is chosen to align the left camera to this system. $R_R$ is then computed (typically $R_R = R R_L$) to align the right camera to the same system. This ensures that in the new frame, the translation vector $t'$ has the form $[b, 0, 0]^T$.

3.  **Compute Rectification Homographies:**
    Calculate the homography matrices $H_L$ and $H_R$ that map points from the original images to the rectified images:
    $$ H_L = K' R_L K_L^{-1} $$
    $$ H_R = K' R_R K_R^{-1} $$
    Here, $K'$ is the intrinsic matrix for the rectified view. It is typically chosen to be the same as $K_L$ (or $K_R$) but may be scaled to maximize the field of view while ensuring the entire scene remains within the image bounds (to avoid excessive cropping or fisheye distortion).

4.  **Image Remapping (Warping):**
    Apply the computed homographies $H_L$ and $H_R$ to the original left and right images. For each pixel in the rectified output grid, calculate the corresponding coordinates in the source images using the inverse homographies and interpolate the pixel values (e.g., using bilinear or bicubic interpolation).

The resulting images satisfy the rectified epipolar constraint $y_L = y_R$, enabling efficient 1D stereo matching.