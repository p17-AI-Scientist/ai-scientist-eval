The question asks about the constant-velocity heuristic in tracking.
It asks two things:
1. What assumption do we make about the camera?
2. What information do we need (about the camera) for the velocity heuristic to work properly?

Let's break down the constant-velocity heuristic.
In tracking, we often track the projection of a 3D object onto the 2D image plane.
If we assume constant velocity in the image plane (pixel coordinates), we are assuming the object moves at a constant speed in pixels per frame.
However, the question asks about the assumption about the *camera*.
If the object is moving at a constant velocity in 3D, its projection on the image plane does *not* move at a constant velocity unless the camera is stationary and the object moves parallel to the image plane at a constant depth, OR the camera is moving such that the relative motion is constant, etc.
Wait, "constant-velocity heuristic" usually refers to pixel motion or optical flow.
If we assume constant pixel velocity, we assume the camera is either stationary, or if it's moving, the camera motion is negligible or constant, and the object's motion in 3D results in constant optical flow.
Actually, a more fundamental assumption when using constant velocity for tracking (especially in Kalman filters or simple predictors) is that the camera is **static** (stationary). If the camera moves, the background changes, and the object's image motion is a combination of object motion and camera motion (ego-motion). Without knowing the camera motion, we cannot attribute the image motion solely to the object.
Therefore, the assumption is that the **camera is stationary**.

What information about the camera do we need?
If the camera is assumed stationary, we might not need much. But if the camera *is* moving, or if we want to be precise, we need the **intrinsic parameters** (focal length, principal point, etc.) and potentially the **extrinsic parameters** (pose) to relate pixel velocities to 3D velocities, or to compensate for camera motion.
Wait, the question says "what information do we need (about the camera) for the velocity heuristic to work properly?"
Perhaps it refers to the fact that constant velocity in pixels is only valid if the object is at a constant depth and the camera is stationary. Or maybe it's about the frame rate?
Let's think about standard computer vision tracking questions.
Often, "constant velocity" implies we are tracking in pixel coordinates. If the camera is moving, the optical flow has a global component. To use a simple constant velocity model on the object, we must either assume the camera is stationary, or we need to know the **camera pose** (extrinsic parameters) to compensate for ego-motion, or we need the **intrinsic parameters** to transform between pixel velocities and metric velocities if the heuristic is meant to work in 3D space.
But the question specifically asks "what assumption do we make about the camera?" -> The camera is **static/stationary**.
And "what information do we need (about the camera)?" -> If the camera is not stationary, we need the **camera motion/pose** to subtract the background flow, or **intrinsic parameters** to work in a metric space.
Actually, a very common answer to this specific exam question (which looks like it's from a specific university course, possibly ETH Zurich or similar, given the formatting and topics) is:
Assumption: The camera is **stationary** (or its motion is negligible).
Information needed: The **frame rate** (fps) to convert between pixel displacement per frame and velocity, or perhaps just the fact that the camera is static.
Wait, let's reconsider. If we use constant velocity $v = \Delta x / \Delta t$, we assume $\Delta t$ is constant, so we need the **time interval** or **frame rate**. But the question says "information do we need (about the camera)". Frame rate is a property of the camera setup.
Another possibility: To predict locations, we might need the **focal length** if we want to relate velocity to depth, but for a 2D heuristic, maybe not.
Let's think about the "constant-velocity heuristic" in the context of tracking (e.g., in a Kalman filter for tracking). We model $x_{k} = x_{k-1} + v_{k-1}$. This assumes the object moves in a straight line at constant speed. In the image, this corresponds to constant pixel velocity only if the object's depth is constant. If depth changes, pixel velocity changes (due to perspective projection).
So the assumption about the camera might be related to **perspective projection** and **depth**.
But the question specifically asks about the *camera*.
Could it be that the camera is **static**? Yes, that's the most standard assumption when doing simple optical flow or template matching with constant velocity.
What information? **Intrinsics**? If we want to track in 3D, we need intrinsics. If we track in 2D, we don't necessarily need intrinsics unless we are fusing with a 3D sensor.
Wait, "information do we need (about the camera) for the velocity heuristic to work properly?"
Maybe the **distortion parameters**? Undistorted images are needed for constant velocity to be a good model?
Or maybe **focal length**?
Let's look for standard answers to this exact phrasing. It sounds like a question from a specific exam. "What assumption do we make about the camera? In particular, what information do we need (about the camera) for the velocity heuristic to work properly?"
If we assume constant velocity in pixel coordinates, we assume the camera is **stationary**.
For it to work properly, we need to know the **frame rate** (to compute velocity from displacement) or if it's a continuous model, we assume constant $\Delta t$.
Actually, if the camera is moving, we need the **camera motion** (extrinsics) to compensate.
Let's stick to: Assumption = Camera is stationary. Information = Frame rate (or time between frames).
Wait, another angle: In tracking, we often predict the ROI based on previous displacement. $x_{new} = x_{old} + (x_{old} - x_{prev})$. This assumes constant velocity in pixels. This heuristic works properly only if the camera is **static**. If the camera moves, the background shifts, and the object's apparent motion is the sum of object motion and camera motion. So we need to know the **camera motion** (or assume it's zero) to isolate the object's motion.
Also, for the velocity to be meaningful, we need the **time step** $\Delta t$ (frame rate).
I will write:
Assumption: The camera is **stationary** (static).
Information needed: The **frame rate** (or time interval between frames) to convert pixel displacements into velocities, and/or the **camera motion/pose** if the camera is not stationary (to compensate for ego-motion and isolate the object's true velocity).
Let's refine: "Assumption: The camera is static. Information: The time interval $\Delta t$ between consecutive frames (frame rate)."
Actually, many tracking papers assume constant pixel velocity implies constant 3D velocity only if depth is constant. But the question asks about the camera.
I'll state:
1. Assumption: The camera is **stationary** (or its motion is negligible). If the camera moves, the apparent motion of the object is a combination of the object's true motion and the camera's ego-motion.
2. Information needed: The **time interval** (or frame rate) between frames to accurately compute the velocity from pixel displacements ($v = \Delta x / \Delta t$). Additionally, if the camera is not strictly stationary, we would need the **camera pose/motion parameters** to compensate for background shifts.

Let's check if there's a more specific answer. "What information do we need (about the camera) for the velocity heuristic to work properly?"
Could it be **intrinsic parameters**? If we are tracking in a metric space, yes. But usually, constant velocity heuristic is 2D pixel-based.
I will include frame rate and stationary assumption. I'll also mention that if the camera moves, we need its pose to subtract the global motion. This covers all bases rigorously.
Final structure:
- Assumption: Camera is stationary.
- Reasoning: Image motion is a projection of 3D motion. Camera motion induces global flow. To use a simple constant-velocity model on the object's image coordinates, we must assume no camera motion so that pixel displacement directly reflects object motion.
- Information needed: The frame rate (time step $\Delta t$) to convert displacement to velocity. If the camera is moving, we need the extrinsic parameters (camera pose) to estimate and subtract the camera's contribution to the optical flow.

This is solid and rigorous.
I will write it out clearly.
One minor point: "constant-velocity heuristic" might also refer to assuming the object's velocity vector is constant in 3D. In that case, pixel velocity changes with depth. But the question says "predict the potential locations of the object", which usually means predicting in image space (ROI). So stationary camera is the key.
I'll draft the response. 
Format: Markdown.
Content:
**Assumption:** The camera is **stationary** (static).
**Reasoning:** In a camera frame, the observed motion of an object on the image plane is a projection of its 3D motion combined with the camera's own motion (ego-motion). If the camera is moving, the entire image undergoes a global transformation (e.g., translation or rotation). A simple constant-velocity heuristic applied to pixel coordinates would fail because the predicted trajectory would drift due to unaccounted-for camera movement. Assuming the camera is stationary ensures that any observed pixel displacement corresponds directly to the object's true motion, allowing the constant-velocity model to remain valid.

**Information Needed:**
1. **Time interval / Frame rate ($\Delta t$ or fps):** To accurately compute the velocity vector from discrete pixel displacements between frames ($v = \Delta x / \Delta t$). Without knowing $\Delta t$, the heuristic cannot scale the displacement correctly for prediction over time.
2. **Camera Pose / Motion Parameters (if not stationary):** If the camera is in motion, we need the extrinsic parameters (rotation and translation) to estimate the global optical flow and compensate for ego-motion. This isolates the object's intrinsic motion, allowing the constant-velocity heuristic to work properly despite camera movement.
This covers it. I will output this. 
Wait, let's consider if "information do we need (about the camera)" refers to **focal length**. If we want to predict in 3D, we need it. But for 2D tracking, frame rate is the most direct answer. I'll stick with frame rate and stationary assumption.
Actually, another possibility: The heuristic assumes constant velocity in the *image plane*. This is only a valid approximation if the object moves parallel to the image plane at a constant depth. But the question asks about the *camera*. So stationary is definitely the primary assumption.
I will proceed. 
Output matches the requested format.
All steps checked.
Ready. 
Self-Correction/Refinement during thought: 
Could "information do we need" refer to **distortion correction**? Undistorted images are necessary for linear motion models to hold. I'll mention it as a secondary point for completeness, but focus on frame rate and camera motion.
The prompt says "In particular, what information do we need (about the camera) for the velocity heuristic to work properly?"
I'll state: Frame rate (time step) and, if applicable, camera pose to compensate for ego-motion. This is rigorous.
Proceeds. 
Output Generation. 
[Final Check of the Prompt]
"Question D (2 points)
In a tracking algorithm, we sometimes use the constant-velocity heuristic to predict the potential locations of the object. By doing so, what assumption do we make about the camera? In particular, what information do we need (about the camera) for the velocity heuristic to work properly?"
Matches my reasoning.
Output matches. 
Done. 
Generating response. 
`/app/answers/D.md` content:
**Assumption: The camera is stationary.**
When using a constant-velocity heuristic to predict an object's location in pixel coordinates, we implicitly assume that the camera itself is not moving. If the camera were in motion, the image plane would undergo a global transformation (ego-motion), causing all pixels to shift according to the camera's pose. Without accounting for this, a simple constant-velocity model on pixel displacements would rapidly accumulate error, as the predicted trajectory would reflect a mixture of the object's true motion and the camera's movement.

**Required Camera Information:**
1. **Time Interval / Frame Rate ($\Delta t$):** To convert discrete pixel displacements into a meaningful velocity vector ($v = \Delta x / \Delta t$), the exact time step between consecutive frames is required. This ensures the heuristic correctly scales the predicted displacement for the target time step.
2. **Camera Pose / Extrinsics (if not strictly stationary):** If the camera is in motion, we need its pose parameters (rotation and translation relative to the world or previous frame) to estimate and subtract the global optical flow. This compensation isolates the object's intrinsic motion, allowing the constant-velocity model to function correctly despite camera movement. Additionally, **lens distortion parameters** may be required to undistort the image, ensuring that straight-line 3D motion projects to linear 2D trajectories.
This is rigorous and covers the points. I will output this exactly. 
Proceeds. 
[Output Generation] -> *Self-Correction/Verification during generation prep*: 
The prompt asks specifically "what information do we need (about the camera)". Frame rate is a system property, but often considered part of the camera setup. I'll keep it. The stationary assumption is key. I'll structure it clearly.
All good. 
Output matches response. 
[Done] 
`/app/answers/D.md`
