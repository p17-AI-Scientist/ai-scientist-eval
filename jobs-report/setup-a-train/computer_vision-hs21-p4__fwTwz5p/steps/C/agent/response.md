

**Main Benefit of Rectification**

The main benefit of stereo rectification is that it transforms the epipolar geometry such that corresponding points in the left and right images lie on the **same horizontal scanline** (i.e., they share the same $y$-coordinate).

In an unrectified image pair, finding the corresponding point for a pixel $(u, v)$ requires searching along a slanted epipolar line in the other image. After rectification, the correspondence search is constrained to a **1D horizontal line**. This significantly simplifies the stereo matching algorithm, reduces computational complexity (by eliminating the need to search a 2D area or a complex curve), and allows for the use of efficient 1D matching algorithms (e.g., simple block matching, correlation, or dynamic programming along rows).

**How to Perform Rectification**

Rectification is a geometric transformation that warps the images so that the epipolar lines become horizontal. The process generally involves the following steps:

1.  **Estimate Relative Pose:** Determine the relative rotation $R$ and translation $T$ (the baseline) between the two cameras. This is typically done by detecting feature matches in both images and estimating the Essential Matrix (if intrinsic parameters $K$ are known) or Fundamental Matrix (if unknown), followed by decomposition (e.g., using SVD).

2.  **Compute New Camera Rotations:** Calculate new rotation matrices $R_{left}'$ and $R_{right}'$ (or a common rotation $R_{new}$) for both cameras. The goal is to rotate the camera coordinate systems such that their optical axes are parallel to the baseline vector (the line connecting the two camera centers).
    *   Mathematically, we construct new camera projection matrices $P_{left}' = K [R_{left}' | 0]$ and $P_{right}' = K [R_{right}' | 0]$.
    *   The rotations are chosen such that the epipoles (the projection of one camera center into the other image) are moved to infinity or aligned horizontally (specifically, the epipolar lines become horizontal, meaning the epipoles lie on the horizontal axis or at infinity).

3.  **Project and Warp:** For each pixel in the original images, map it to the new rectified coordinate system.
    *   Project the pixel into 3D space using the original camera model.
    *   Transform the 3D point into the new rectified camera frame using the computed rotation.
    *   Project the 3D point back onto the 2D image plane of the new camera.
    *   Since the new pixel coordinates are generally non-integer, apply image interpolation (e.g., bilinear or bicubic) to generate the final rectified images.

4.  **Optional Adjustment:** Often, the focal length or image cropping is adjusted to maximize the overlapping field of view in the rectified images, as the rotation may introduce black borders.