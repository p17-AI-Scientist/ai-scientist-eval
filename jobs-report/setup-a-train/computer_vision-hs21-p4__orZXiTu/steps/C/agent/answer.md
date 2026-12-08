**Main benefit.** Rectification transforms the two stereo images so that the epipolar lines become horizontal and aligned with the image scanlines. Then a point in the left image can only correspond to a point in the right image on the **same row**, so stereo matching reduces from a 2D search to a 1D search along scanlines. This greatly reduces computation, avoids most false correspondences, and lets us represent the result by a single horizontal disparity
\[
d(x,y)=x_L-x_R
\]
at each pixel. It also makes the standard relation \(Z=fB/d\) directly applicable.

**How to perform rectification.**
1. **Calibrated case:** Given the intrinsic matrices \(K_L,K_R\) and the relative rotation \(R\) and translation \(t\) between the cameras, rotate each camera into a common virtual orientation whose \(x\)-axis is parallel to the baseline. The new virtual cameras have the same orientation, parallel optical axes, and coplanar image planes. This is achieved by choosing a common rotation \(R_{\text{rect}}\) and applying the appropriate rectifying rotations to each camera. Then the mappings are homographies
   \[
   H_L=K_L R_{\text{rect},L} K_L^{-1},\qquad
   H_R=K_R R_{\text{rect},R} K_R^{-1},
   \]
   up to the choice of common focal length and image center.
2. **Uncalibrated case:** Estimate the fundamental matrix \(F\) from point correspondences. Find homographies \(H_L,H_R\) that map the epipoles to infinity and make the epipolar lines horizontal, i.e.
   \[
   H_R^{-T} F H_L^{-1}
   \]
   has the form of a matrix whose epipolar lines are horizontal scanlines. Equivalently, the transformed epipoles should be at infinity in the horizontal direction.
3. **Resampling:** Warp each original image using its rectifying homography, interpolating pixel values, and crop to the common overlapping region. After this, corresponding points lie on the same image row, and dense stereo matching can be performed along horizontal scanlines.
