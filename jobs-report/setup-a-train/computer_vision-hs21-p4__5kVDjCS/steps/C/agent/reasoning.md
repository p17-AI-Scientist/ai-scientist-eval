The user wants the answer to Question C from a Computer Vision exam.
The topic is Stereo / MVS.
Question C asks about:
1. The main benefit of image pair rectification for stereo matching.
2. How to perform the rectification.

**Part 1: Main Benefit**
- Without rectification, epipolar lines are not horizontal and aligned. To match a pixel $(u, v)$ in the left image, one would have to search along a slanted line in the right image.
- With rectification, epipolar lines become horizontal and aligned. This means for a pixel $(u, v)$ in the left image, the corresponding pixel in the right image must lie on the same row $v$.
- Benefit: Reduces the 2D search problem to a 1D search problem (along the horizontal line). This significantly simplifies the matching algorithm, reduces computational complexity, and makes it easier to implement algorithms like semi-global matching (SGM) or simple block matching.

**Part 2: How to do rectification**
- **Goal:** Transform both images such that the epipolar lines are horizontal and the cameras are effectively in the same plane with the baseline parallel to the x-axis.
- **Steps:**
    1.  **Camera Calibration:** Need intrinsic parameters ($K_L, K_R$) and extrinsic parameters ($R, t$) describing the rotation and translation between the two cameras.
    2.  **Define New Camera Pose:** We need a new coordinate system for the rectified images. A common approach is to place the new optical centers on the baseline connecting the two original optical centers, or to place the new optical axes parallel to the baseline. A standard choice is to compute a new rotation matrix $R_{rect}$ such that the new epipolar plane is horizontal.
    3.  **Compute Transformation Matrices:** Calculate the rectification transformation matrices $M_L$ and $M_R$ for the left and right cameras.
        - These are often derived as $M_L = K_{new} R_{rect} K_{old}^{-1}$ and similarly for the right.
        - Specifically, $R_{rect}$ is chosen so that the new translation vector $t'$ has only an x-component (along the baseline) and the optical axes are parallel.
    4.  **Warping/Remapping:** Apply the computed homographies (or projective transformations) to the original images. This involves:
        - For each pixel in the output rectified image, map it back to the corresponding pixel in the source image.
        - Use interpolation (bilinear or bicubic) to fill in the pixel values.
    5.  **Result:** The two rectified images have aligned rows. The epipolar constraint is satisfied by $v_1 = v_2$.

**Structure of the answer:**
1.  **Benefit:** State clearly the reduction from 2D search to 1D search. Mention computational efficiency and algorithmic simplification.
2.  **Method:**
    - Mention calibration parameters ($R, t, K$).
    - Describe the geometric goal (epipolar lines horizontal, cameras coplanar).
    - Describe the mathematical process (computing rectification homographies/matrices $H_L, H_R$ or $M_L, M_R$).
    - Describe the image warping step.

Let's refine the "How to do it" part to be rigorous.
- We have fundamental matrix $F$ or essential matrix $E$.
- We want to find new projection matrices $P_L' = K' R_L'$ and $P_R' = K' R_R'$ such that the third row of the essential matrix is zero (epipolar lines horizontal).
- A standard method (Bouguet's method) involves rotating the coordinate systems so that the baseline is horizontal.
- Step 1: Compute rectification matrices $R_L$ and $R_R$.
    - $R_L$ rotates the left camera to a new orientation.
    - $R_R$ rotates the right camera to the same new orientation.
    - Usually, $R_L$ is chosen to align the new optical axis with the line connecting the two optical centers (or parallel to the baseline).
    - Then $R_R$ is computed to align with $R_L$.
- Step 2: Compute homographies $H_L = K_{new} R_L K_{old}^{-1}$ and $H_R = K_{new} R_R K_{old}^{-1}$. Note: $K_{new}$ is often the same as $K_{old}$ but might be rescaled/fisheye corrected.
- Step 3: Remap images using $H_L$ and $H_R$.

Let's write the answer clearly.

**Answer Draft:**

**Main Benefit:**
The primary benefit of image rectification is simplifying the stereo correspondence problem. Without rectification, for a point in the left image, its corresponding point in the right image lies somewhere on a slanted epipolar line. This requires a 2D search. Rectification transforms the stereo pair such that corresponding epipolar lines become horizontal and aligned (i.e., they lie on the same image scanline). Consequently, the 2D search problem is reduced to a 1D search along the horizontal row. This drastically reduces computational complexity and simplifies the implementation of matching algorithms (e.g., block matching, semi-global matching).

**How to perform rectification:**
1.  **Calibration:** Obtain the intrinsic matrices ($K_L, K_R$) and the relative extrinsic parameters (rotation $R$ and translation $t$) between the two cameras.
2.  **Compute Rotation Matrices:** Calculate new rotation matrices $R_L$ and $R_R$ for the left and right cameras.
    *   The goal is to rotate the cameras so that their optical axes are coplanar with the baseline and parallel to each other (specifically, parallel to the x-axis of the new coordinate system).
    *   A common strategy is to define a new coordinate system where the origin is the midpoint of the baseline, the x-axis points from left to right along the baseline, and the z-axis is orthogonal to the baseline.
    *   $R_L$ rotates the left camera to this new orientation. $R_R$ is then determined by $R_R = R R_L$ (rotating the right camera's pose relative to the new frame).
3.  **Compute Rectification Homographies:** Calculate the projective transformation matrices (homographies) $H_L$ and $H_R$ for the left and right images:
    $$ H_L = K_{new} R_L K_L^{-1} $$
    $$ H_R = K_{new} R_R K_R^{-1} $$
    Here, $K_{new}$ is the intrinsic matrix for the rectified view (often chosen to be the same as $K_L$ but potentially scaled to keep the field of view within bounds, or computed to minimize fisheye distortion).
4.  **Image Warping:** Remap the pixels of the original left and right images using $H_L$ and $H_R$ respectively. This involves mapping every pixel in the rectified output coordinates to the corresponding coordinates in the source images and interpolating the intensity values.
5.  **Result:** The output images satisfy the epipolar constraint $y_1 = y_2$, allowing for 1D matching.

This looks complete and rigorous enough for a 3-point question. I will format it nicely in Markdown.

One detail: $K_{new}$ is often just $K$ but might need resizing to avoid cropping too much of the image. The question asks "how should we do the rectification", so the high-level steps are sufficient.

Double check the "how":
- We need $R$ and $t$.
- We want $t'$ to be along x-axis, say $[T, 0, 0]^T$.
- We need $R$ such that the epipolar plane is horizontal.
- The standard derivation involves finding the eigenvector of $tt^T$ or similar, but simply stating "compute rotation matrices to align the baseline with the x-axis" is the core geometric insight.
- Then apply the homographies.

Final check of the question: "Briefly explain how should we do the rectification?"
So I don't need to derive the Bouguet equations, just the procedure.

Procedure:
1. Calibrate ($K, R, t$).
2. Compute new camera orientations ($R_L, R_R$) such that the epipolar plane is horizontal and optical centers lie on the x-axis.
3. Compute homographies $H_L, H_R$.
4. Remap images.

This is concise and correct.

One small addition: "briefly explain".
I will structure it with "Benefit" and "Procedure".

Benefit:
- Reduces 2D search to 1D search.
- Epipolar lines become horizontal and collinear.
- Simplifies matching algorithms.

How to:
- Input: $K_L, K_R, R, t$.
- Step 1: Compute rectification rotations $R_L, R_R$.
    - $R_L$ aligns the new optical axis with the baseline (or parallel to it).
    - $R_R$ aligns the right camera to the new frame.
    - Specifically, we want the new translation $t'$ to be along the x-axis $[b, 0, 0]^T$.
- Step 2: Compute homographies $H_L = K_{new} R_L K_L^{-1}$ and $H_R = K_{new} R_R K_R^{-1}$.
- Step 3: Warp images using these homographies to get rectified images where $y_L = y_R$.

This is solid.

The prompt asks for "rigorous reasoning".
For the benefit: Explain *why* 1D is better (computational cost, simplicity).
For the method: Explain the geometric transformation involved (aligning the baseline).

I will write the answer now.

One detail on $K_{new}$: Usually $K_{new}$ is chosen to be the same as $K_L$ (or $K_R$) but sometimes scaled to ensure the entire field of view is visible or to maximize the field of view within the original bounds. I will mention $K_{new}$ generally.

Let's refine the "How" part to be very clear.
1. Estimate camera parameters ($K_L, K_R, R, t$).
2. Determine new camera parameters ($K', R_L, R_R$) such that the epipolar plane is horizontal. This means the new translation vector $t'$ lies along the x-axis, i.e., $t' = [b, 0, 0]^T$.
3. Compute the rectification homographies $H_L$ and $H_R$ which map the original image coordinates to the rectified image coordinates:
   $H_L = K' R_L K_L^{-1}$
   $H_R = K' R_R K_R^{-1}$
4. Remap the original images using $H_L$ and $H_R$ via interpolation.

This is the standard algorithmic description.

Final check on the "Benefit" part.
Is there any other benefit?
- It allows for the use of efficient 1D cost aggregation (like in SGM).
- It simplifies the definition of the search space.
- It makes the visualization of disparity maps easier (horizontal lines).
The main one is definitely 2D to 1D search reduction.

I'm ready.

Format: `/app/answers/C.md`
Content: Markdown with LaTeX.

**Answer:**
### Main Benefit of Image Rectification

The main benefit of stereo image pair rectification is the **reduction of the correspondence search space from 2D to 1D**.

Without rectification, the epipolar lines in the two images are generally slanted and distinct. To find the match for a pixel $(u, v)$ in the left image, one must search along a corresponding epipolar line in the right image. This 2D search is computationally expensive and complex to implement efficiently.

Rectification applies a projective transformation to both images such that:
1.  The epipolar lines become **horizontal**.
2.  The corresponding epipolar lines in the left and right images are **collinear** (i.e., they lie on the same scanline).

As a result, for a pixel $(u, v)$ in the rectified left image, the corresponding point in the rectified right image is guaranteed to have the same row coordinate $v$. This constrains the search to a single horizontal line, significantly reducing computational complexity and simplifying the implementation of stereo matching algorithms (e.g., block matching, semi-global matching).

### How to Perform Rectification

Rectification is performed by computing and applying projective transformations (homographies) to the original images. The procedure is as follows:

1.  **Camera Calibration:**
    Obtain the intrinsic matrices $K_L$ and $K_R$ for the left and right cameras, and the relative extrinsic parameters: the rotation matrix $R$ and translation vector $t$ (baseline) that define the pose of the right camera relative to the left camera.

2.  **Compute New Camera Orientations:**
    Determine new rotation matrices $R_L$ and $R_R$ for the left and right cameras such that the new epipolar plane is horizontal.
    *   Geometrically, we want to rotate the cameras so that the baseline lies along the x-axis of the new coordinate system.
    *   A common approach is to choose $R_L$ such that the new optical axis is parallel to the baseline, and then compute $R_R = R R_L$ to align the right camera to this new frame.
    *   This ensures that in the new coordinate system, the translation vector $t'$ has the form $[b, 0, 0]^T$.

3.  **Compute Rectification Homographies:**
    Calculate the homography matrices $H_L$ and $H_R$ that map points from the original images to the rectified images:
    $$ H_L = K' R_L K_L^{-1} $$
    $$ H_R = K' R_R K_R^{-1} $$
    Here, $K'$ is the intrinsic matrix for the rectified images. It is often chosen to be identical to $K_L$ (or $K_R$) but may be scaled to maximize the field of view while keeping the image within the original bounds (to avoid excessive cropping or fisheye distortion).

4.  **Image Remapping (Warping):**
    Apply the computed homographies $H_L$ and $H_R$ to the original left and right images. For each pixel in the rectified output grid, calculate its corresponding coordinates in the source images using the inverse of the homography and interpolate the pixel values (e.g., bilinear interpolation).

The result is a pair of rectified images where the epipolar constraint is satisfied by $y_L = y_R$, enabling efficient 1D stereo matching.

This looks perfect.

One tiny thing: the prompt says "Give rigorous reasoning for each claim".
Reasoning for benefit: 2D search is $O(N^2)$ or similar per pixel vs 1D is $O(N)$. Also simplifies the cost function definition.
Reasoning for method: The homography transforms the image plane such that the projection geometry aligns the epipolar lines.

I will stick to the drafted text as it is rigorous enough for an exam answer.

One check on "rigorous reasoning".
Claim: Benefit is 1D search.
Reasoning: The epipolar constraint $x'^T F x = 0$ defines a line. In general $F$ has many non-zero elements. After rectification, $F$ becomes a specific canonical form where the epipolar lines are $y' = y$. This is a mathematical simplification of the constraint.

Claim: Method involves $R, t$.
Reasoning: We are changing the reference frame. The new projection matrices $P' = K' R_{rect} P$ must satisfy the condition that the epipoles are at infinity (specifically $[1, 0, 0]^T$ in the image plane, which corresponds to the vanishing point of the horizontal lines). This is achieved by aligning the rotation such that the baseline is horizontal.

I think the drafted response covers this sufficiently.

Final Polish:
Ensure LaTeX is used for math.
Ensure structure is clear.

The question asks "how should we do the rectification".
The steps are:
1. Calibrate.
2. Compute $R_L, R_R$.
3. Compute $H_L, H_R$.
4. Warp.

This is the standard "Bouguet's method" approach without naming it necessarily, but describing the steps.

I will output the text now.
The file path is `/app/answers/C.md`.
I will write the content for that file.

One detail: "Only this file is graded."
I will provide just the markdown content.

The prompt includes "Figures: /app/images/step-B-1.png" in the previous question context, but here just "Question C". No figure provided for C, which is standard for this type of question.

Ready.

Answer:
### Main Benefit of Image Pair Rectification

The primary benefit of stereo image pair rectification is the **reduction of the correspondence search problem from 2D to 1D**.

In a general stereo setup, the epipolar lines in the two images are slanted and not aligned. To find the matching pixel for a point $x$ in the left image, one must search along a corresponding epipolar line $l'$ in the right image (defined by $l' = Fx$, where $F$ is the fundamental matrix). This requires a 2D search over the image domain.

Rectification applies a projective transformation to both images such that the epipolar lines become **horizontal and collinear**. Specifically, for every pixel $(u, v)$ in the left image, its corresponding pixel in the right image lies on the same horizontal scanline $v$. This reduces the search space to a 1D line segment, which significantly decreases computational complexity and simplifies the implementation of matching algorithms (e.g., semi-global matching, block matching).

### Procedure for Rectification

Rectification is achieved by computing and applying projective transformations (homographies) to the original images. The steps are as follows:

1.  **Camera Calibration:**
    Obtain the intrinsic parameter matrices $K_L$ and $K_R$ for the left and right cameras, and the relative extrinsic parameters: the rotation matrix $R$ and translation vector $t$ (baseline) describing the pose of the right camera relative to the left camera.

2.  **Compute New Camera Orientations:**
    Calculate new rotation matrices $R_L$ and $R_R$ for the left and right cameras such that the new epipolar plane is horizontal.
    *   Geometrically, we rotate the cameras so that the baseline connecting the two optical centers lies along the x-axis of the new coordinate system.
    *   A standard approach (e.g., Bouguet's method) is to define a new coordinate system where the origin is the midpoint of the baseline, the x-axis points from left to right along the baseline, and the z-axis is orthogonal to the baseline.
    *   $R_L$ is chosen to align the left camera's optical axis with this new system.
    *   $R_R$ is then computed to align the right camera's optical axis parallel to the left camera's new optical axis (specifically, $R_R = R R_L$).

3.  **Compute Rectification Homographies:**
    Calculate the homography matrices $H_L$ and $H_R$ which map coordinates from the original images to the rectified images:
    $$ H_L = K' R_L K_L^{-1} $$
    $$ H_R = K' R_R K_R^{-1} $$
    Here, $K'$ is the intrinsic matrix for the rectified view. It is typically chosen to be the same as $K_L$ (or $K_R$) but may be scaled to maximize the field of view while ensuring the entire scene remains within the image bounds (to avoid excessive cropping or fisheye distortion).

4.  **Image Remapping (Warping):**
    Apply the computed homographies $H_L$ and $H_R$ to the original left and right images. For each pixel in the rectified output grid, calculate the corresponding coordinates in the source images using the inverse homographies and interpolate the pixel values (e.g., using bilinear or bicubic interpolation).

The resulting images satisfy the rectified epipolar constraint $y_L = y_R$, enabling efficient 1D stereo matching.

This is the final answer. I will put it in the box.
Wait, I need to output just the content. The user asked "Write your complete answer to /app/answers/C.md".
Since I am an AI text model, I will provide the text that should go into that file.

The prompt says "Only this file is graded." and "Your reply is saved verbatim as that file."
So I just output the markdown.

Double check the points: 3 points.
Benefit (1-1.5 pts)
Method (1.5-2 pts)
The answer is balanced.

One minor point: The question asks "how should we do the rectification".
The answer "Compute R, t, then homographies, then warp" is the correct high-level algorithmic description.
I don't need to write code.

Final check on LaTeX.
$\Delta d$ was used in previous question.
Here I use $K, R, t, H$.
Standard notation.

I'm good to go.
