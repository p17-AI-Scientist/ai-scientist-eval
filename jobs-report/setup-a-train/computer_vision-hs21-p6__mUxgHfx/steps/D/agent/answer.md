The constant-velocity heuristic predicts the next image location by extrapolating the object’s recent image velocity, e.g.
\[
\hat{x}_{t+1}=x_t+v_t\Delta t.
\]
This is valid only if the apparent image velocity is approximately constant over the prediction interval.

If the camera moves, the observed image motion is the sum of the object’s own motion and the camera-induced motion. Therefore, using a constant image velocity as if it were the object’s velocity implicitly assumes that the **camera is stationary**, or at least that any camera motion is known and compensated for. Otherwise, camera translation/rotation can change the apparent velocity and make the prediction point to the wrong location.

For the velocity heuristic to work properly when the camera is not static, we need information about the camera’s motion, i.e. its **ego-motion/odometry over time**—translation and rotation (or camera velocity) with correct timestamps. In practice we also need the camera **calibration/intrinsics** to convert between image and normalized/world coordinates, and for camera translation the object depth may be needed because the image displacement caused by camera motion depends on depth. With a static camera, no camera-motion information is needed; with a moving camera, the camera motion must be known so that it can be removed from the measured image velocity before extrapolation.
