The user wants me to answer Question D from a Computer Vision exam about tracking.

**Question D Analysis:**
*   **Topic:** Constant-velocity heuristic for predicting object locations.
*   **Core Question 1:** What assumption does this make about the camera?
*   **Core Question 2:** What information about the camera is needed for this heuristic to work properly?

**Reasoning:**
1.  **Constant-velocity heuristic:** This assumes that the object's position $x_t$ evolves linearly over time: $x_t = x_{t-1} + v \Delta t$. It implies that the object is moving with a constant velocity vector in the image plane (or 3D space, but usually in tracking, we talk about image plane coordinates unless 3D is specified).
2.  **Camera assumption:** If we are tracking in 2D image coordinates and assuming constant velocity, we are implicitly assuming that the *camera is stationary* (fixed) or that the camera's motion is negligible/known and compensated for. If the camera is moving (e.g., handheld or on a drone), the image features move even if the object is stationary (optical flow due to ego-motion).
    *   More specifically, for the velocity heuristic to map directly to image pixel displacement, the camera must be static.
    *   Alternatively, if the camera *is* moving, we need to know its motion (ego-motion) to subtract the background flow.
3.  **Information needed:**
    *   To predict locations based on previous velocity, we primarily need the previous positions $x_{t-1}, x_{t-2}$ to estimate $v$.
    *   However, the question asks specifically about *information needed (about the camera)*.
    *   If the camera is assumed to be static: The answer is simply that the camera is static.
    *   If the camera is *not* static but we still want to use the heuristic effectively: We need the **camera intrinsics** (focal length, principal point) to convert image coordinates to metric space if we are tracking physical velocity, or we need the **camera extrinsics/pose** (position and orientation) to compensate for ego-motion.
    *   Usually, in a standard context like KLT or simple feature tracking, if we assume constant velocity in the *image*, we assume the camera is **static**.
    *   If the question implies 3D tracking or robust tracking, we need the **intrinsic matrix $K$** to define the coordinate system, but mostly, the heuristic relies on the camera being **stationary**.
    *   Let's look at the phrasing: "what assumption do we make about the camera?" -> The camera is stationary (or moving linearly at constant velocity if we account for it, but usually it means stationary).
    *   "what information do we need (about the camera)..." -> If the camera is moving, we need its **motion/pose** (extrinsics) to distinguish object motion from camera motion.
    *   Let's consider the simplest interpretation: The heuristic works in pixel coordinates. $x_{t+1} = x_t + (x_t - x_{t-1})$. This works if the background isn't moving. If the camera moves, the background moves. So, assumption = Camera is stationary. Information needed = None (implicit assumption) OR if the camera *is* moving, we need its **intrinsics/extrinsics** (pose) to remove the global motion.
    *   Wait, is it asking about the *intrinsic* parameters? Velocity in pixels is not the same as velocity in the world. If we want to track an object in the real world, we need intrinsics. But "tracking algorithm" usually implies 2D bounding box or keypoint tracking.
    *   Let's reconsider the "constant-velocity heuristic". It's often used in Kalman filters or simple predictors.
    *   Assumption: The camera frame is fixed. (No ego-motion).
    *   Information needed: If the camera *is* moving, we need to know the **camera motion** (extrinsic parameters) to compensate. Or, perhaps simpler: we need the **focal length/intrinsics** if we assume constant velocity in *world coordinates* and project them, but usually, constant velocity is assumed in *image coordinates* for simple trackers.
    *   Let's look for a standard interpretation in CV courses.
    *   If we track object $O$ in image $I$. $\dot{x} = c$.
    *   Assumption: Camera is static.
    *   Info needed: If the camera is moving, we need the **camera pose** (position/orientation) or **intrinsic calibration** to transform between image velocity and world velocity.
    *   Actually, usually, the answer is: Assumption: **Camera is stationary**. Info needed: **None** (or strictly, we need to ensure the camera is static).
    *   However, maybe the question implies: What if the camera is moving? Then we need **Intrinsic and Extrinsic parameters**.
    *   Let's try to cover both bases. The primary assumption is that the camera is static. If the camera is not static, we need to know the **camera's motion (ego-motion)** or **pose** to compensate for the global optical flow.

    *   Alternative interpretation: The heuristic assumes the object moves linearly in the *image plane*. This is only valid if the camera is static and the object doesn't rotate/zoom significantly.
    *   Let's stick to the camera aspect.
    *   Assumption: **The camera is stationary.**
    *   Information needed: **The camera's pose (extrinsic parameters) or intrinsic parameters** (specifically, if we are doing 3D tracking or if the camera is moving, we need to know $K$ and the motion vector to subtract the background flow).

    *   Let's refine. If I just say "Camera is stationary", that covers the assumption. If the camera is moving, I need **Intrinsics and Extrinsics**.
    *   Is there a simpler answer? Maybe "The camera is fixed".
    *   Let's look at the "information needed" part again. "What information do we need (about the camera) for the velocity heuristic to work properly?"
    *   If the camera is moving, the heuristic $x_{t+1} = x_t + v$ fails unless we subtract the camera motion. To do that, we need the **camera motion** (extrinsics).
    *   Maybe the question refers to **focal length**? If the object moves closer/further, pixel velocity changes. But constant velocity heuristic usually assumes 2D planar motion or distant objects.
    *   Let's assume the standard "Static Camera" assumption.
    *   What if the question implies: To use the heuristic, we assume the object moves at constant velocity. This is a kinematic assumption. The camera assumption is that the *frame of reference is inertial* (i.e., camera is static).
    *   Information needed: If the camera is not static, we need **Intrinsics** (to know the projection geometry) and **Extrinsics** (to know the camera movement).

    *   Let's formulate the answer clearly.
    *   Assumption: The camera is **stationary** (or its motion is negligible).
    *   Information needed: If the camera is moving, we need the **camera's pose (extrinsic parameters)** to compensate for ego-motion (global flow). Alternatively, we need **intrinsic parameters** if we are tracking 3D velocity projected to 2D, but "stationary" is the most direct assumption for 2D tracking heuristics.
    *   Actually, usually, we just need **none** if the camera is static. But the question asks "what information do we need...". This implies there might be a dependency.
    *   Maybe the answer is: We assume the camera is **stationary**. If it is not, we need the **camera intrinsics/extrinsics** to estimate and remove the background flow.

    *   Let's check if there's a specific "velocity heuristic" context. In KLT or Lucas-Kanade, we assume brightness constancy. In feature tracking (e.g., matching), constant velocity predicts where the feature will be in the next frame. This works best if the camera is static.
    *   If the camera is moving, the features move due to parallax. We need **Epipolar geometry** or **Camera Intrinsics/Extrinsics** to predict the match.
    *   So, Assumption: Camera is static.
    *   Information needed: If camera is moving, we need **Intrinsics and Extrinsics** (or specifically the **motion vector**).

    *   Let's write a comprehensive answer.
    *   Assumption: The camera is stationary.
    *   Information needed: The camera's **intrinsic and extrinsic parameters** (pose) are needed to compensate for camera motion (ego-motion) if the camera is not stationary.

    *   Is there anything about **frame rate**? No, that's time step.
    *   Is there anything about **distortion**? Maybe, but less critical for "heuristic".

    *   Let's go with:
        1.  Assumption: The camera is stationary.
        2.  Info needed: Camera motion parameters (pose/extrinsics) to subtract ego-motion.

    *   Wait, could it be simpler? "We assume the camera is fixed. We need no additional info."
    *   But the question asks "what information do we need...". This suggests the answer isn't "none".
    *   Maybe the answer is: We assume the camera is static. If it's not, we need **Intrinsics** to define the coordinate system, but usually **Extrinsics** are the key for motion compensation.
    *   Let's provide the most robust answer.

    *   **Assumption:** The camera is stationary (fixed relative to the scene).
    *   **Information Needed:** The **camera's pose** (extrinsic parameters: position and orientation) or the **global motion vector** of the camera. This is required to distinguish object motion from camera-induced optical flow (ego-motion) and to compensate for the background movement so that the constant-velocity model applies to the object relative to the static world.

    *   Another angle: If we are tracking in *world* coordinates, we need **Intrinsics** to map image velocity to world velocity. But "tracking algorithm" usually implies 2D.
    *   I will stick to the Stationary Camera assumption and the need for Pose/Extrinsics if moving.

    *   Structure:
        *   Assumption: Camera is stationary.
        *   Info needed: Camera extrinsics (pose) to compensate for ego-motion.

    *   Let's refine the "Info needed" part. If the camera is moving, the heuristic $x_{t+1} = x_t + \Delta x$ fails because the background moves. To fix this, we need to estimate the camera motion. To do that, we need **Intrinsic and Extrinsic** parameters (or at least the motion vector estimated from background). But the question asks what info we need *about the camera*.
    *   Maybe just **Camera Intrinsics**? If I know the focal length, I can project 3D velocity? No.
    *   Let's stick to **Camera Pose/Extrinsics**.

    *   Final check:
        *   Assumption: Camera is static.
        *   Info needed: Camera pose (extrinsics).

    *   Is it possible the question refers to **focal length**? If the object is at depth $Z$, velocity $V$ projects to $v = f V / Z$. If we assume constant velocity in pixels, we assume $Z$ is constant or $V/Z$ is constant. This doesn't require camera info.
    *   The "camera assumption" is definitely about the camera's own motion.

    *   One more possibility: The question might be about **Temporal resolution/Frame rate**. We need to know $\Delta t$ to compute velocity. But that's not "about the camera" specifically, it's about the sequence.
    *   I will focus on **Stationary Assumption** and **Pose/Extrinsics**.

    *   Drafting the response:
        *   Assumption: The camera is stationary (or moving with constant velocity).
        *   Information needed: The **extrinsic parameters** (pose) of the camera. If the camera is moving, we need its pose to compensate for the global optical flow (ego-motion), ensuring that the predicted displacement reflects the object's motion relative to the scene, not the camera's movement.

    *   I will also mention **Intrinsics** just in case, as they are needed to map between coordinate systems if doing 3D, but Extrinsic is the critical one for the "heuristic" in image space vs world space. Actually, if we just track pixels, we don't need intrinsics unless we are compensating for 3D motion.
    *   Let's stick to Extrinsic/Pose for ego-motion compensation.

    *   Wait, is there a case where we need **Distortion parameters**? Yes, for wide angles. But that's secondary.

    *   Let's provide the answer:
        1. Assumption: Camera is stationary.
        2. Info needed: Camera Pose (Extrinsics) to account for ego-motion.

    *   Wait, looking at the point value (2 points), it's likely a concise answer.
    *   Assumption: Camera is stationary.
    *   Info needed: Camera motion / Pose.

    *   Let's write it out.
