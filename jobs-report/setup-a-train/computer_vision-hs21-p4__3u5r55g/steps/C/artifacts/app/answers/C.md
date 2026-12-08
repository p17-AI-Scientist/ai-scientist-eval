The **main benefit of stereo rectification** is that it turns the epipolar geometry into a very simple form: corresponding epipolar lines become **horizontal and row-aligned** in both images. As a result, a point in the left image can only match points in the **same row** of the right image, so stereo matching is reduced from a 2D search to a 1D search along image rows. This:

- greatly reduces computation,
- avoids most false matches off the epipolar line,
- makes disparity a simple horizontal difference \(d=x_L-x_R\),
- enables efficient dense stereo matching and straightforward triangulation.

In the ideal rectified case, the epipoles are at infinity and the stereo baseline is parallel to the image \(x\)-axis.

## How rectification is done

For calibrated cameras with known intrinsic matrices \(K_1,K_2\) and relative rotation \(R\) and translation \(\mathbf t\) between them:

1. **Estimate the relative pose** between the two cameras, or equivalently the epipolar geometry.
2. **Choose a common rectified camera orientation** such that:
   - the two optical axes are parallel,
   - the baseline direction is aligned with the new \(x\)-axis,
   - the new \(y\)-axes are perpendicular to the baseline and consistent in both cameras.
3. **Construct rectification rotations** \(R_1\) and \(R_2\) that rotate the left and right camera frames into this common orientation.
4. **Apply homographies** to the images:
   \[
   H_1 = K R_1 K_1^{-1}, \qquad H_2 = K R_2 K_2^{-1},
   \]
   where \(K\) is the common rectified intrinsic matrix. If the intrinsics are already equal and the images are simply rotated, this reduces to applying the appropriate rotations.
5. **Warp and resample** both images using these homographies, typically with bilinear interpolation, and crop to the common overlapping region so that corresponding rows align.

After rectification, epipolar lines are horizontal, and matching can be performed row by row.
