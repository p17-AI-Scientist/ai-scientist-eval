We need answer C. Need rigorous but brief. Need explain main benefit: epipolar lines become horizontal, correspondences have same row, reduces 2D search to 1D along scanline, simplifies and speeds matching, avoids false matches, enables disparity map. Explain rectification: rotate cameras / apply homographies to image planes such that optical axes parallel, baseline horizontal, epipoles at infinity. Need mention calibration? Two methods: if calibrated, compute rotation R aligning baseline with x-axis and apply K R K^{-1}? Actually rectification transforms each image by homography such that epipolar lines horizontal and corresponding points same y. For uncalibrated, estimate fundamental matrix, compute projective transformations H1,H2 mapping epipoles to infinity and F to skew? But question likely asks how should we do rectification: use camera projection matrices/calibration to find rotations aligning epipolar geometry, warp images with homographies, resample. Need mention principal points, focal lengths, distortion correction. Need rigorous.

Let's craft answer with definition and steps. Main benefit: reduces correspondence search from 2D to 1D (same scanline), lower complexity, less ambiguity, allows dense matching and disparity d=x_l-x_r; pixel rows correspond, disparity only horizontal. It also makes stereo geometry standard.

How to do: For calibrated stereo: given K_l,K_r,R,t. Compute rectifying rotation R_rect with rows: r1 = t/||t|| (new x axis along baseline), r2 orthogonal to r1 and old optical axis, r3 = r1×r2. New camera matrices K_new R_rect K_l^{-1}, K_new R_rect R^T? Need check. Standard Bouguet. New projection matrices: P1 = K [R_rect | -R_rect C1], P2 = K [R_rect R^T | -R_rect R^T C2]? Simpler: choose virtual camera orientations so both have same orientation and baseline along x; apply homographies H_l = K_new R_rect K_l^{-1} to left, H_r = K_new R_rect R^T K_r^{-1} to right? Let's derive or present as homography mapping old image to rectified. If camera has K, R, then image point x = K R X_c (with world?). Rectified coordinate x' = K_new R_rect X_c. Old x = K R X_c => X_c = R^T K^{-1} x. x' = K_new R_rect R^T K^{-1} x. For right same R_r. If left R=I, H_l = K_new R_rect K_l^{-1}; right H_r = K_new R_rect R_r^T K_r^{-1}. Yes.

Also lens distortion correction before rectification. Compute overlap and bounding box; warp with bilinear interpolation; crop common region. For uncalibrated: estimate F, find epipoles, compute H1,H2 so H2^{-T} F H1^{-1} has form [0 0 0;0 0 -1;0 1 0]? Actually mapping epipoles to infinity; then points have same y. Need mention.

Question 3 points, brief. Need final answer in Markdown. Only file content. Let's produce with bullet points, formulas. Need include main benefit clearly first. Maybe mention not "removes need for matching"? It simplifies.

Need ensure exact. Let's formulate.

Need answer as content of /app/answers/C.md. No extra. Use Markdown.

Potential issue: "Briefly explain how should we do rectification" maybe from lecture: "Compute homography using 8 point algorithm? Rectification algorithm: find epipole, map to infinity, etc." Could include both calibrated and uncalibrated.

Let's answer:

Main benefit: epipolar constraint becomes simple: corresponding points lie on same horizontal scanline; search 1D, disparity d = x_L - x_R; reduces computational cost and ambiguity and enables dense disparity.

How: 
1. Undistort images.
2. If calibrated, use K_L,K_R,R,t. Define new common orientation R_rect with x-axis along baseline t; y,z perpendicular. New intrinsic K_rect (often average). Warp left/right by homographies H_L = K_rect R_rect K_L^{-1}, H_R = K_rect R_rect R_R^T K_R^{-1}; (left R_L=I if world frame left). This makes projection matrices same rotation, baseline horizontal. 
3. If uncalibrated, estimate F from correspondences; find epipoles e_L,e_R; choose H_L,H_R mapping epipoles to points at infinity (e.g., [1,0,0]^T) and transforming F to a matrix with horizontal epipolar lines; warp.
4. Resample with interpolation, crop overlap.

Need mention "same focal length and principal point" for row alignment? In rectified pair, y coordinates equal for same point. Use common K. Good.

Need rigorous reasoning: Because epipolar plane intersects rectified image planes in horizontal lines at same y; so y_L=y_R. The epipolar constraint x_R^T F x_L=0 becomes y_L=y_R (or v=0). Search along row.

Let's final.