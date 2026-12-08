The constant-velocity heuristic predicts the next image position as
\[
x_{k+1}\approx x_k+v_k\,\Delta t,
\]
where \(v_k\) is the apparent image velocity measured between previous frames. This is a **camera-relative** prediction: it assumes the target’s apparent motion in the image is approximately constant over the prediction interval.

Consequently, we implicitly assume that the camera is either:

- **stationary**, or  
- moving in a **known and compensated** way, so that the measured image velocity is due mainly to the target and not to uncontrolled camera ego-motion.

If the camera translates or rotates, the target’s image velocity changes with camera motion and with scene depth, so a simple constant-velocity rule in image coordinates is generally invalid unless ego-motion is removed.

For the heuristic to work properly, we need:

1. **Camera motion information**, i.e. the camera pose/velocity over time (from odometry, IMU, or structure-from-motion), if the camera is not static. This is needed to compensate ego-motion.
2. **Camera intrinsics/calibration** if pixel motion must be converted to geometric motion, or if camera rotation/translation is to be compensated in 3D.
3. **Timing information**: the frame timestamps or frame interval \(\Delta t\), since velocity prediction requires a known time step.
4. Optionally, **depth information** when compensating for camera translation, because image motion caused by camera translation depends on the target’s depth.

If the camera is fixed and the frame rate is constant, the heuristic reduces to assuming roughly constant pixel velocity between frames; no camera ego-motion compensation is required.
