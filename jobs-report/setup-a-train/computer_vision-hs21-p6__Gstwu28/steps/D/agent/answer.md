The constant-velocity prediction is usually applied in image coordinates as

\[
\hat{p}_{t+1}=p_t+v_t\Delta t,\qquad 
v_t=\frac{p_t-p_{t-1}}{\Delta t}.
\]

This assumes that the observed image velocity of the object is approximately constant over the prediction interval. Implicitly, the camera is assumed to be **stationary**, or at least its motion must be negligible or already known and compensated for. If the camera moves, the measured image velocity is the relative velocity of the object with respect to the camera:

\[
v_{\text{image}} = v_{\text{object/camera}} + v_{\text{camera-induced}}.
\]

Thus, without compensation, a moving camera can make a stationary or constant-velocity object appear to move differently, and the velocity heuristic will predict the wrong location.

For the heuristic to work properly with a moving camera, we need information about the camera’s motion, i.e. its **ego-motion** between frames: rotation and translation, or an equivalent camera velocity/homography. We also need the camera **intrinsic calibration** \(K\) (focal lengths, principal point, and ideally distortion parameters) to map image motion correctly, and for general 3D translation we need depth or scene structure. In addition, the time interval between frames \(\Delta t\) must be known; for constant frame rate it is simply the inverse frame rate.

Therefore, the simplest valid assumption is that the camera is fixed. If it is moving, the velocity heuristic requires known camera motion/calibration so that camera-induced image motion can be compensated before predicting the object’s future image position.
