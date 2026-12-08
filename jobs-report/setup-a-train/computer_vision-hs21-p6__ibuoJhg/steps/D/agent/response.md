

### Assumption about the Camera
The assumption is that the **camera is stationary** (i.e., the camera has no motion between frames).

### Reasoning
The constant-velocity heuristic models the object's trajectory as a linear progression in the image plane ($x_{k} \approx x_{k-1} + v$). This model assumes that the change in the object's position is solely due to its own motion. However, if the camera moves, it introduces **ego-motion** (or parallax), causing the entire scene to shift in the image frame. A stationary object would appear to move in the image with a complex, non-linear trajectory determined by the camera's rotation and translation. Therefore, a simple constant-velocity model can only accurately predict locations if the camera is fixed, ensuring that the observed motion is purely due to the object.

### Information Needed
To make the velocity heuristic work properly when the camera is moving, we need information about the **camera's motion (ego-motion)** between frames. Specifically, we need the **rotation and translation** (camera pose) to compensate for the background flow. By estimating the camera's pose, we can subtract the camera-induced displacement from the observed object motion, thereby isolating the object's true trajectory. This allows the constant-velocity heuristic to function correctly on the residual motion. Additionally, if the prediction is in 3D world coordinates rather than 2D image coordinates, **camera intrinsics** (such as focal length and principal point) are required to relate pixel displacements to physical dimensions.