

### Main Benefit of Stereo Image Rectification

The primary benefit of stereo image rectification is the **simplification of the correspondence problem** from a 2D search to a 1D search.

In a general stereo setup, the epipolar lines in the two images are not aligned. For a pixel $p_L$ at coordinates $(u_L, v_L)$ in the left image, its corresponding point $p_R$ in the right image lies on a specific epipolar line. Finding the match requires searching along this curve (or line), which is computationally expensive and complex to implement.

Rectification applies a transformation to both images such that the epipolar lines become **horizontal and collinear**. This imposes the constraint that corresponding points must lie on the same image row (scanline). Therefore, for a pixel $(u_L, v_L)$ in the left image, the search for the corresponding point in the right image is restricted to the single row $v = v_L$. This reduces the computational complexity significantly and allows for efficient, real-time dense stereo matching algorithms.

### How to Perform Rectification

The rectification process typically involves the following steps:

1.  **Camera Calibration:** Determine the intrinsic matrices ($K_L, K_R$) and the extrinsic parameters (rotation matrix $R$ and translation vector $T$) that describe the pose of the right camera relative to the left camera.

2.  **Define New Coordinate System:** Define a new stereo geometry where the baseline lies along the X-axis and the optical axes of both cameras are parallel to the Z-axis. This ensures the epipoles are at infinity. The new focal length ($f_{rect}$) and principal point ($c_{rect}$) are usually chosen to be the average of the original parameters or simply the parameters of one camera to minimize distortion.

3.  **Compute Rotation Matrices:** Calculate the rotation matrices $R_L$ and $R_R$ for the left and right cameras. These rotations transform the points from the original camera coordinate systems into the new rectified coordinate system. The rotations are chosen such that the new optical axes are parallel.

4.  **Compute Homographies:** Compute the homography matrices ($H_L$ and $H_R$) that map pixel coordinates from the original images to the rectified images. The formula for the left image homography is:
    $$ H_L = K_{rect} R_L K_L^{-1} $$
    Similarly for the right image:
    $$ H_R = K_{rect} R_R K_R^{-1} $$

5.  **Image Warping:** Apply the inverse of the homographies to the original images to generate the rectified pair. For each pixel in the rectified output image, its coordinates are mapped back to the original image using $H^{-1}$, and the pixel value is interpolated (e.g., bilinear interpolation) from the original image.