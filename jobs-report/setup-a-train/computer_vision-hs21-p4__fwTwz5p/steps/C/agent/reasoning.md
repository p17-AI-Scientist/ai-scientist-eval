The user wants me to answer Question C about stereo image rectification.

**Question Analysis:**
- **Topic:** Stereo / MVS (Multi-View Stereo)
- **Points:** 3 points
- **Sub-questions:**
    1. What is the main benefit of image pair rectification for stereo matching?
    2. Briefly explain how should we do the rectification?

**Part 1: Main Benefit**
- In unrectified stereo, corresponding points $(u, v)$ in the left image and $(u', v')$ in the right image lie on epipolar lines. These lines are generally slanted and curved (in perspective projection).
- To find the match for a point, you have to search along the entire epipolar line. This is a 1D search problem but along a potentially long and complex line.
- After rectification, the epipolar lines become horizontal and parallel to the x-axis.
- The main benefit is that the search for corresponding points is constrained to a **single horizontal scanline** (1D search) instead of a 2D search or a search along a slanted line. This drastically reduces the computational complexity and simplifies the matching algorithm (e.g., allowing simple block matching or correlation along rows). It also aligns the images for visualization.

**Part 2: How to do it**
- **Goal:** Transform both images such that the epipolar lines are horizontal and aligned.
- **Steps:**
    1. **Estimate Geometry:** Determine the relative pose (rotation $R$ and translation $T$) between the two cameras, often using feature matching and RANSAC to estimate the Essential or Fundamental matrix. Decompose this to get $R$ and $T$.
    2. **Define New Camera Coordinates:** The goal is to rotate the two camera coordinate systems so that their optical axes are parallel to the baseline vector (or at least coplanar and parallel to the image plane x-axis).
    3. **Rotation:** Compute new rotation matrices $R_{left}'$ and $R_{right}'$ (or a common rotation $R_{new}$ applied to both) such that the new optical axes are parallel. A common strategy is to define a new camera frame where the baseline lies along the x-axis, or the optical axes are parallel to the baseline plane. A simple approach is to rotate the cameras so their principal points are aligned and their optical axes are parallel to the line connecting the two camera centers (the baseline).
    4. **Projection:** Apply these rotations to the 3D points or directly compute the mapping for each pixel in the original images to the new rectified image coordinates using the camera intrinsic matrix $K$.
    5. **Interpolation:** Since the new pixel grid usually doesn't align perfectly with the original integer pixel coordinates, use image resampling (interpolation) to generate the rectified images.
    6. **Optional - Re-projection:** Sometimes the focal length is adjusted to maximize the field of view (zoom out), or the images are cropped.

**Drafting the Answer:**

*   **Benefit:** The primary benefit is reducing the correspondence search from a 2D area (or a slanted epipolar line) to a **1D horizontal line**. In rectified images, corresponding points $(x, y)$ and $(x', y')$ share the same vertical coordinate ($y = y'$). This simplifies the stereo matching algorithm significantly, as the search is restricted to a single scanline, reducing computational cost and simplifying matching logic (e.g., dynamic programming or simple sliding window).

*   **How to do it:**
    1.  **Compute Relative Pose:** Estimate the rotation $R$ and translation $T$ (baseline) between the two cameras, typically by matching features and fitting an Essential or Fundamental matrix.
    2.  **Define Rectified Frame:** Construct new rotation matrices for both cameras such that their optical axes are parallel to the baseline vector (the line connecting the two camera centers). Specifically, the new camera planes are rotated so that the epipolar lines become horizontal.
    3.  **Apply Transformation:** For each pixel in the original images, project it into 3D space using the original camera model, rotate it into the new rectified camera coordinate system, and then project it back onto the 2D rectified image plane using the intrinsic parameters.
    4.  **Resample:** Since the mapped coordinates are generally non-integer, use interpolation (e.g., bilinear) to create the final rectified images.

Let's refine the "How to do it" part to be concise but rigorous.
- Step 1: Estimate relative pose ($R, t$).
- Step 2: Compute new rotation matrices. A common method is to align the optical axes with the baseline. Let $u$ be the unit vector of the baseline. The new camera matrices are formed by rotating the original cameras such that their principal rays lie in the plane defined by the original optical axis and the baseline, and are parallel to the baseline.
- Step 3: Generate the rectified images by warping the original images using the computed homographies (for planar scenes) or perspective transforms derived from the new camera projections.

Actually, for general 3D, it's a projective transformation (homography) for each image if we assume the scene is at infinity, or more generally a warping based on the new camera model.
Simpler explanation:
1. Estimate $R, T$.
2. Compute new rotation matrices $R_l', R_r'$ such that the optical axes are parallel.
3. Reproject pixels.

Let's write it out clearly.

**Structure:**
1.  **Main Benefit:** Explain epipolar constraint reduction to 1D search.
2.  **Procedure:**
    *   Estimate geometry ($R, T$).
    *   Compute new camera orientations (rotations) to make optical axes parallel.
    *   Warp/Resample images to new grid.

Let's double check the "how should we do the rectification" part.
Usually involves:
1.  Find matching features.
2.  Estimate Essential Matrix $E$ (calibrated) or Fundamental Matrix $F$ (uncalibrated).
3.  Decompose $E$ to get $R, T$.
4.  Define new camera matrices $P_{new} = K [R_{new} | 0]$.
    *   $R_{new}$ is chosen such that the third column (optical axis direction) is aligned with the baseline direction (or the plane containing both optical axes is aligned such that epipolar lines are horizontal).
    *   Actually, usually we want the epipolar lines to be horizontal. This means the y-coordinate of the epipole should be zero.
    *   So, we rotate the cameras so that the epipoles are at infinity (parallel optical axes) or simply move the epipoles to the sides with $y=0$.
    *   Standard approach: Rotate cameras so optical axes are parallel to the baseline.
5.  Apply the transformation to the image pixels (warping).

I will formulate the answer now.
