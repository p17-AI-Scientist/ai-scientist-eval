The main benefit of image-pair rectification is that it turns the general epipolar geometry into a **standard horizontal stereo geometry**: corresponding points lie on the **same image row** in the two rectified images. Therefore the correspondence search becomes **one-dimensional along a scanline**, instead of a two-dimensional search. This greatly reduces computation and ambiguity, and it gives a direct disparity \(d=x_L-x_R\) from which depth follows as \(Z=fB/d\). It also enables dense stereo matching and simple left-right consistency checks.

For rectified images, the epipolar constraint becomes simply

\[
y_L=y_R,
\]

so for a pixel \((x_L,y)\) in the left image, its match in the right image is searched only on row \(y\).

**How to perform rectification.**

1. **Remove lens distortion** first, using the calibrated camera model, so that the images obey a pinhole model.

2. **Calibrated case.** Given intrinsic matrices \(K_L,K_R\), relative rotation \(R\), and translation \(t\), choose a common virtual camera orientation \(R_{\text{rect}}\) whose \(x\)-axis is parallel to the baseline \(t\). Then both rectified cameras have the same orientation, and the baseline is horizontal. With a common rectified intrinsic matrix \(K_{\text{rect}}\), warp the images by homographies
   \[
   H_L=K_{\text{rect}}R_{\text{rect}}K_L^{-1},
   \qquad
   H_R=K_{\text{rect}}R_{\text{rect}}R_R^{T}K_R^{-1},
   \]
   where \(R_L,R_R\) are the original camera rotations. This makes the two rectified projection matrices differ only by a horizontal translation.

3. **Uncalibrated case.** Estimate the fundamental matrix \(F\) from point correspondences, compute the two epipoles \(e_L,e_R\), and find homographies \(H_L,H_R\) that map the epipoles to infinity and transform the epipolar lines into horizontal lines. Equivalently, choose \(H_L,H_R\) such that the rectified fundamental matrix has the form
   \[
   H_R^{-T}F H_L^{-1}
   =
   \begin{bmatrix}
   0&0&0\\
   0&0&-1\\
   0&1&0
   \end{bmatrix},
   \]
   up to scale, which enforces horizontal epipolar lines.

4. **Resample and crop.** Warp both images with the computed homographies using bilinear or bicubic interpolation, then crop to the common overlapping region so that every row contains valid left-right correspondences.
