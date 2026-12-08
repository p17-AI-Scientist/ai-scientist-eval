The user wants me to answer Question C about stereo image rectification.

**Question Analysis:**
1.  **Main Benefit:** Why do we rectify stereo images?
    *   Without rectification, finding corresponding points involves searching along curved epipolar lines.
    *   With rectification, epipolar lines become horizontal and aligned.
    *   This reduces the correspondence problem from a 2D search (area) to a 1D search (line).
    *   It simplifies the matching algorithm significantly, reducing computational cost and complexity.

2.  **How to do it:** What is the process?
    *   **Calibration:** First, we need the intrinsic ($K$) and extrinsic ($R, T$) parameters of both cameras.
    *   **Define a new coordinate system:** We need to define a new stereo pair geometry.
        *   The new baseline usually lies along the X-axis.
        *   The optical axes are parallel to the new Z-axis.
        *   The epipoles are at infinity.
    *   **Transformation:** Compute a homography (or rotation matrices $R_{left}, R_{right}$) to warp the images.
        *   For each camera, apply a rotation to align its optical axis with the new coordinate system's Z-axis.
        *   Apply a translation to align the cameras so their optical centers are at the same depth $Z$ (usually).
    *   **Reprojection:** Map the pixel coordinates from the original image to the rectified image using the calculated transformations. This often involves resizing or warping the image, potentially cropping it.

**Drafting the Answer:**

*   **Part 1: Benefit**
    *   The core problem in stereo matching is finding the corresponding point in the right image for a pixel in the left image.
    *   In the general case, the epipolar line is not horizontal. One must search for a match along this line.
    *   Rectification aligns the two images such that corresponding points lie on the same horizontal scanline (row).
    *   This transforms the correspondence problem from a 2D search (searching a region) to a 1D search (searching a single row).
    *   Benefit: Reduces computational complexity, simplifies the matching algorithm, and makes dense stereo matching feasible in real-time.

*   **Part 2: How to do it**
    *   Step 1: Camera Calibration. Obtain intrinsics ($K_L, K_R$) and extrinsics ($R, T$) describing the pose of the right camera relative to the left.
    *   Step 2: Define Target Geometry. We want a new camera system where the optical axes are parallel and the baseline is along the X-axis. The new rotation matrices $R_L'$ and $R_R'$ are computed. A common strategy is to compute the average of the two camera orientations or align them to a new coordinate system.
    *   Step 3: Compute Homographies/Warping. Calculate the transformation matrices. Usually, we compute a rotation $R_{new}$ that aligns the baseline with the X-axis and optical axes with Z. Then compute the homography $H$ for each image: $H = K_{new} R_{new} K_{old}^{-1}$ (ignoring translation for the rotation part of the warping).
    *   Step 4: Image Warping. Apply the calculated warping functions to the original images to generate the rectified images. This maps pixels from the original image to the new rectified coordinate system.

**Refining the Answer for "Rigorous Reasoning":**
*   Mention epipolar geometry.
*   Explain that rectification imposes the constraint $y_1 = y_2$.
*   Mention the steps: Calibration -> Coordinate System Definition -> Homography Computation -> Warping.

**Final Polish:**
*   Start with the benefit clearly.
*   Then explain the process step-by-step.

Let's write it out.

**Answer Structure:**
1.  **Main Benefit:**
    *   Reduces the search space for correspondence from 2D to 1D.
    *   Epipolar lines become horizontal and collinear.
    *   Simplifies the algorithm (no need for complex epipolar line search).
2.  **How to do it:**
    *   Calibration ($K, R, T$).
    *   Define new coordinate system (baseline on X-axis, optical axes parallel to Z-axis).
    *   Compute rotation matrices $R_L, R_R$ to align cameras to this new system.
    *   Compute homographies $H_L, H_R$ to warp the images.
    *   Warp the images.

This looks solid. I will format it as Markdown.

One detail: The prompt asks for "how should we do the rectification?".
I should mention:
1.  Calibrate cameras to get $K$ and $(R, t)$.
2.  Define a new stereo system (e.g., baseline on x-axis, optical axes parallel).
3.  Compute the rotation matrices $R_L$ and $R_R$ that transform the original camera coordinates to the new rectified coordinates.
4.  Compute the homography for each image: $H = K_{rect} R K_{original}^{-1}$.
5.  Warp the images using $H$.

This is the standard algorithm.

Let's double check the points. 3 points.
- Benefit: 1-1.5 points.
- How to: 1.5-2 points.

The explanation needs to be rigorous.
"Epipolar constraint": $x_2^T F x_1 = 0$. After rectification, $x_2 = [u_2, v, 1]^T$ and $x_1 = [u_1, v, 1]^T$. So $v$ is the same.
This means for every pixel $(u_1, v_1)$ in the left image, we only need to search along the line $v = v_1$ in the right image.

How to do it:
1.  **Calibration:** Determine intrinsic matrices $K_L, K_R$ and the relative rotation $R$ and translation $T$ between the two cameras.
2.  **New Coordinate System:** Define a new coordinate system for the rectified pair. Typically, the new baseline lies on the X-axis, and the optical axes of both cameras are parallel to the new Z-axis. The new focal length and principal point are usually kept the same or averaged to minimize distortion.
3.  **Transformation Matrices:** Calculate the rotation matrices $R_L$ and $R_R$ that transform points from the original camera coordinate systems to the new rectified coordinate system.
    *   $R_L$ and $R_R$ are chosen such that the new epipoles are at infinity (i.e., the lines connecting corresponding points are horizontal).
4.  **Homographies:** Compute the homography matrices for the left and right images:
    *   $H_L = K_{rect} R_L K_L^{-1}$
    *   $H_R = K_{rect} R_R K_R^{-1}$
    *   (Note: The translation part is handled by the warping logic, usually we just care about the rotation for the "rectification" part of the geometry).
5.  **Warping:** Apply the inverse of these homographies to the original images to generate the rectified images. Each pixel in the rectified image is filled by interpolating from the original image.

This seems complete. I will write the final response.

One small check: Is the prompt asking for code? No, "Write your complete answer... in Markdown".
"Only this file is graded."

Okay, ready to write.
I will structure it with "Main Benefit" and "Procedure".

**Main Benefit:**
The primary benefit of stereo image rectification is to simplify the correspondence problem.
- In unrectified stereo images, the epipolar lines are curved and not necessarily horizontal. To find the corresponding point for a pixel $p_L$ in the left image, one must search along the epipolar line in the right image, which is a 2D search (searching along a curve).
- Rectification transforms the image pair such that the epipolar lines become horizontal and perfectly aligned. This means that for a point $(u, v)$ in the left image, its corresponding point in the right image must lie on the same row $v$.
- This reduces the search space from 2D (area) to 1D (line). This significantly reduces computational complexity and allows for efficient dense stereo matching algorithms.

**How to do it:**
1.  **Camera Calibration:** First, the intrinsic parameters ($K_L, K_R$) and extrinsic parameters (rotation $R$ and translation $T$ defining the pose of the right camera relative to the left) must be determined.
2.  **Define New Geometry:** We define a new coordinate system for the rectified pair. A common choice is to align the baseline with the X-axis and the optical axes of both cameras parallel to the Z-axis.
3.  **Compute Rotation Matrices:** Calculate rotation matrices $R_{new, L}$ and $R_{new, R}$ that align the original camera orientations with the new geometry. This ensures the new epipoles are at infinity.
4.  **Compute Homographies:** Calculate the homography matrices for the left and right images:
    $$ H_L = K_{rect} R_{new, L} K_L^{-1} $$
    $$ H_R = K_{rect} R_{new, R} K_R^{-1} $$
    (Where $K_{rect}$ is the intrinsic matrix of the new rectified system, often set to $K_L$ or an average).
5.  **Image Warping:** Finally, warp the original images using the calculated homographies. For every pixel in the rectified output image, map its coordinates back to the original image using $H^{-1}$ and interpolate the pixel values.

This looks perfect. I'll format it nicely.
The user wants "rigorous reasoning". I will ensure the explanation of the 2D to 1D reduction is clear.

One detail: "Figure 1" in previous question showed standard geometry. I don't need to reference it here specifically, but the context is standard stereo.

Final check of the question: "Briefly explain how should we do the rectification?"
My 5 steps are a brief but complete explanation.

I will write the answer now.
