

To use a constant-velocity heuristic for predicting object locations, the following assumptions and information regarding the camera are required:

**Assumption: The Camera is Stationary**
The primary assumption is that the camera is **stationary** (fixed in position and orientation) relative to the scene.
*Reasoning:* The constant-velocity heuristic assumes that the object's displacement in the image plane, $\Delta x = x_t - x_{t-1}$, is primarily due to the object's own motion. If the camera is moving (e.g., handheld or mounted on a vehicle), it introduces global optical flow (ego-motion). In this case, even a stationary object will appear to move in the image, violating the constant-velocity model which expects the object's trajectory to be linear and independent of background flow.

**Information Needed: Camera Pose (Extrinsic Parameters)**
If the camera is not stationary, or if the heuristic must work in a dynamic environment, we need the **camera's pose** (extrinsic parameters: rotation $R$ and translation $T$) or the **global motion vector**.
*Reasoning:* To apply the heuristic correctly, we must distinguish between motion caused by the object and motion caused by the camera. By knowing the camera's pose or estimating the ego-motion, we can transform the image coordinates into a static world coordinate system (or subtract the global flow). This allows us to predict the object's location based on its true physical velocity rather than its apparent motion in the moving image frame. Additionally, **intrinsic parameters** (focal length, principal point) may be required if the velocity is defined in 3D space and needs to be projected onto the image plane.