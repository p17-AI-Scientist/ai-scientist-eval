The user wants an answer to Question D about tracking, specifically about the constant-velocity heuristic and its implications for the camera.

**Question Analysis:**
1.  **Context:** A tracking algorithm uses a constant-velocity heuristic to predict object locations.
2.  **Question 1:** What assumption do we make about the camera?
3.  **Question 2:** What information (about the camera) is needed for this to work properly?

**Reasoning:**
*   **Constant-Velocity Heuristic:** This usually implies assuming $x_{t} = x_{t-1} + v_{t-1}$, or similar state-space models. In the context of *tracking an object* (like a car or pedestrian), this refers to the object's motion. However, the question asks what assumption this makes about the *camera*.
*   **Camera Motion:** If the camera is moving, a stationary object will appear to move in the image plane. Conversely, if the object is stationary and the camera moves, the object moves.
*   **Assumption:** If we assume constant velocity for the *object* (or just use a heuristic that predicts motion based on past velocity without explicitly modeling camera motion), we are implicitly assuming that the **camera is stationary** (static world assumption). If the camera is moving, the apparent velocity in the image plane ($v_{image}$) is the projection of the object's velocity relative to the camera.
*   **Information Needed:** If the camera *is* moving (e.g., in a handheld camera or autonomous vehicle), to predict where the object will be in the *next frame* given a constant velocity assumption for the *object*, we need to account for the camera's motion. Specifically, we need to know the **camera's motion** (translation and rotation) between frames to compensate for the ego-motion. Alternatively, if we are talking about predicting 3D motion in the world from 2D image motion, we need camera **intrinsic parameters** (focal length, principal point) and potentially **extrinsic parameters** (pose) to relate pixel velocity to world velocity.
*   **Interpretation of "Constant-Velocity Heuristic":**
    *   *Scenario A (Standard Object Tracking in Video):* We track a point in image coordinates. If we predict the next location of the object based on $p_t = p_{t-1} + (p_{t-1} - p_{t-2})$, we assume the object moves linearly in the image. This is only valid if the camera is stationary. If the camera moves, the background moves, and a stationary object moves in the image. So the assumption is: **The camera is static.**
    *   *Scenario B (Motion Compensated Tracking / Ego-motion compensation):* If we want to track a 3D object or a 2D object while the camera moves, we need to separate object motion from camera motion. The "heuristic" might refer to assuming the *relative* motion is constant or modeling the object in 3D. But usually, "constant velocity" in simple trackers (like Mean Shift, KLT, etc.) refers to the motion in the image domain.
    *   Let's look at the wording: "predict the potential locations of the object... what assumption do we make about the camera?"
    *   The most direct answer is that we assume the camera is **stationary** (or its motion is negligible/known and compensated for).
    *   What information do we need? If the camera is moving, we need the **camera pose** (rotation and translation) or the **camera motion vectors** (optical flow of the background) to correct the prediction. If we assume the heuristic works *without* compensation, we assume the camera is fixed. If we assume the heuristic works *with* compensation, we need the **camera intrinsics** (to interpret pixel movement as 3D movement) and **extrinsics** (to handle the projection).

Let's refine the "Assumption".
If I use a Kalman filter with $F = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ (constant velocity model) on image coordinates $(u, v)$, I am assuming the image coordinates evolve linearly.
Image coordinates change linearly only if the camera is static and the object moves at constant velocity in the image plane (which implies a specific 3D motion).
If the camera moves, the image coordinates change due to ego-motion.
So, the assumption is: **The camera is stationary.**

What information is needed?
If the camera is moving, to make the heuristic work (i.e., to predict the object's image location), we need to remove the effect of the camera motion.
So we need the **Camera Motion** (Ego-motion). Specifically, the rotation $R$ and translation $t$ between frames, or the **Camera Intrinsics** (focal length) to relate 2D pixel velocity to 3D depth/speed if we are doing 3D tracking.

However, the question asks "What information do we need... for the velocity heuristic to work properly?"
If the camera is moving, a constant velocity assumption in 2D is invalid.
Maybe the question implies: "If we want to use constant velocity, we need to assume the camera is static. If the camera is NOT static, what info do we need?"
Or maybe it implies: "To apply a constant velocity model to image coordinates, we need to know the camera's intrinsic parameters to relate pixel velocity to spatial velocity?" No, usually heuristics just work in pixels.

Let's consider the "Camera Motion" interpretation.
Assumption: The camera is stationary.
Information needed (if not stationary): Camera pose / motion.

Let's consider the "Perspective/Projection" interpretation.
Assumption: The camera is a pinhole camera (standard assumption).
Information needed: Intrinsics?

Let's go with the **Stationary Camera** assumption.
Reasoning: In image space, a stationary 3D object moves if the camera moves. If we assume constant velocity (linear motion) for the object in the image, we are implicitly assuming the camera is not moving (or the object is moving in a very specific way that cancels camera motion, which is unlikely).
Therefore, the assumption is that the **camera is static**.
Information needed: To apply this to a moving camera scenario (e.g., video stabilization or ego-motion compensation), we need the **Camera Motion** (rotation and translation) to subtract the background flow from the object's flow.

Another angle:
Maybe the "velocity heuristic" refers to assuming the object moves at a constant speed in the *world*.
If so, in the image plane, it doesn't move at constant velocity due to perspective (objects appear to speed up as they approach).
So, if we use a 2D constant velocity filter, we are assuming **Perspective effects are negligible** (small displacement) OR **The camera is far away / Orthographic projection**.
But usually, "constant velocity heuristic" in tracking questions (like in the context of the previous Kalman filter question) refers to the state space model $x_k = x_{k-1} + v_{k-1}$.
If this state vector $x$ is in pixels, and we assume it works, we assume the camera is static.

Let's formulate the answer.
**Assumption:** We assume the **camera is stationary** (or that the camera's motion is negligible).
**Reasoning:** The constant-velocity heuristic models the object's position as changing linearly with time ($x_t = x_{t-1} + v$). In an image, the projection of a 3D point's motion is non-linear (perspective) and is heavily dependent on the camera's own motion (parallax). If the camera moves, a stationary object will appear to move in the image (ego-motion). A simple constant velocity model in 2D cannot account for the complex motion fields induced by camera translation and rotation. Therefore, this heuristic is only valid if the camera is fixed.

**Information Needed:**
If the camera is indeed moving (e.g., in a handheld video), to make the constant-velocity heuristic work for the *object*, we need to know the **camera's motion** (ego-motion) between frames. This allows us to compensate for the background motion (optical flow due to camera movement) so that the residual motion attributed to the object can be modeled by the heuristic. Specifically, we need the **rotation and translation** (pose) of the camera, or equivalently, the **homography/affine transform** describing the camera's movement.

Alternatively, if the question implies we *must* use the heuristic despite the camera moving, we might need **Camera Intrinsics** to convert pixel velocities to 3D velocities? No, usually heuristics are 2D.
I will stick with the Stationary Camera assumption and the need for Ego-Motion compensation (Camera Pose).

Let's double check if there's a simpler interpretation.
Maybe it's about **Frame Rate**? No.
Maybe it's about **Field of View**? No.

Let's consider the phrase "velocity heuristic".
If I track a feature point.
If the camera moves, the feature point moves.
If I assume constant velocity of the *feature point in the image*, I assume the camera is static.
If I want to track an object in the *world* (e.g. a car driving at constant speed), and I use a heuristic in the image, I need to know the camera intrinsics to map the 2D velocity to 3D? No, that's for estimation.
The question asks what assumption we make *about the camera*.
"The assumption is that the camera is stationary."
"What information do we need... for the velocity heuristic to work properly?"
If the camera is moving, we need **Camera Motion / Ego-motion**.

Let's write down the solution clearly.

**Answer Structure:**
1.  **Assumption:** The camera is stationary.
2.  **Reasoning:**
    *   Constant velocity implies linear change in position.
    *   In image space, camera motion causes non-linear and complex displacement of all points (parallax).
    *   Therefore, simple linear prediction fails if the camera moves.
3.  **Information Needed:**
    *   To handle a moving camera, we need the **Camera Pose / Motion** (Rotation and Translation) to compensate for the ego-motion.
    *   Alternatively, if we are talking about 3D tracking, we need **Camera Intrinsics**. But "tracking an object... predict potential locations" usually implies image-space prediction in computer vision exams unless specified "3D tracking".
    *   I will mention Camera Pose/Ego-motion as the primary requirement to decouple object motion from camera motion.

Let's refine the "Information" part.
If the camera is moving, the assumption of constant velocity in the image domain is false.
To make it work, we need to account for the camera motion.
So we need the **camera's motion parameters** (translation and rotation).

Is there any other interpretation?
Maybe "What information do we need about the camera..." -> **Intrinsics**.
Why? Because velocity in pixels depends on focal length. A constant physical velocity results in different pixel velocities for different focal lengths.
If the heuristic assumes "constant pixel velocity", we don't need intrinsics.
If the heuristic assumes "constant physical velocity", we need intrinsics.
The prompt says "predict the potential locations of the object". Locations usually means coordinates $(x, y)$ in the image.
If I predict $(x, y)$ using $x_t = x_{t-1} + \Delta x$, I am predicting pixel coordinates.
This works if the camera is static.
If the camera moves, this prediction is wrong.
So the assumption is: **Camera is stationary**.
To make it work *if the camera is not stationary*, I need to **compensate for camera motion**. This requires **Camera Pose/Extrinsics**.

I will formulate the response focusing on the **Stationary Camera** assumption and the need for **Ego-motion compensation** (Camera Pose/Rotation/Translation).

One more check: Could it be about **Sampling Rate**?
"Constant velocity heuristic" -> $v = \Delta x / \Delta t$.
If $\Delta t$ is not constant, $v$ changes. So we assume constant frame rate? That's trivial.
The camera aspect is more likely "Stationary".

Final plan:
1.  State the assumption: The camera is stationary.
2.  Explain why: Camera motion induces apparent motion in the image (ego-motion) that violates the constant velocity assumption for a stationary or uniformly moving object.
3.  State the information needed: To use the heuristic when the camera moves, we need the **Camera Motion (Ego-motion)**, specifically rotation and translation, to compensate for the background flow.

Another possibility:
If the question implies we are tracking a 3D object.
Assumption: The camera follows a pinhole model? (Too basic).
Assumption: The camera's motion is negligible.
Information needed: Intrinsics?
If I track a car. I predict its location.
If the camera shakes, the prediction is off.
I need to stabilize the image first. Stabilization requires Camera Motion.
So "Camera Motion" is the correct info.

Let's write the response.

**Answer:**
**Assumption:** We assume that the **camera is stationary** (or that the camera's motion is negligible).
**Reasoning:** The constant-velocity heuristic predicts future positions based on the linear progression of the object's coordinates over time ($x_t \approx x_{t-1} + v$). This model assumes that the change in the object's position is solely due to its own motion. However, if the camera moves, it introduces **ego-motion** (parallax), causing stationary objects to appear to move in the image plane with complex, non-linear trajectories. Without accounting for the camera's movement, the object's apparent velocity in the image is a combination of its own velocity and the camera's velocity, making a simple constant-velocity model inaccurate.
**Information Needed:** To make the velocity heuristic work properly when the camera is moving, we need information about the **camera's motion (ego-motion)** between frames. Specifically, we need the **rotation and translation** (camera pose) to compensate for the background flow. By subtracting the camera's induced motion from the total observed motion, we can isolate the object's true motion and apply the constant-velocity heuristic accurately. Additionally, if the heuristic operates in 3D, **camera intrinsics** (focal length, principal point) would be required to convert pixel displacements to real-world velocities. (I will focus on the 2D compensation as it's the most common context for "locations of the object" in tracking).

Wait, looking at the previous question about Kalman Filter, it was about state estimation.
Here, "predict potential locations".
I will stick to the Stationary Camera assumption and the need for Camera Pose/Motion for compensation.

One detail: "What information do we need (about the camera)..."
Maybe just "Camera Intrinsics"?
If I use a Kalman Filter for a car.
If I assume constant velocity.
If the camera moves, the car moves in the image even if it's parked.
I need to know how the camera moved.
So "Camera Motion" is the key.

Let's verify the "1 pt each" or "2 points" distribution.
Question D is 2 points.
1 pt for assumption.
1 pt for information.
Assumption: Camera is static.
Info: Camera motion / Pose.

This seems solid.

One edge case: "What information do we need... for the velocity heuristic to work properly?"
Could it be **Field of View**? No.
Could it be **Sensor Noise**? No.
**Camera Motion** is the physical factor that breaks the heuristic.

Final check on the text to generate.
Markdown format.
Rigorous reasoning.

**Content:**
**Assumption:**
The assumption is that the **camera is stationary** (static world assumption).
**Reasoning:**
The constant-velocity heuristic relies on the linearity of the object's trajectory in the image domain ($x_k = x_{k-1} + v$). In a video sequence, the image position of an object is determined by both the object's motion and the camera's motion (ego-motion). If the camera moves, a stationary object will appear to move in the image plane due to parallax. This apparent motion is generally non-linear and varies across the image. Therefore, a simple constant-velocity model can only accurately predict locations if the camera does not move, ensuring that the observed motion is purely due to the object.

**Information Needed:**
If the camera is not stationary, we need the **camera's motion parameters (ego-motion)**—specifically the **rotation and translation** between consecutive frames—to compensate for the background flow. By estimating the camera's pose (e.g., via feature matching on the background), we can subtract the camera-induced displacement from the observed motion, thereby isolating the object's motion and allowing the constant-velocity heuristic to function correctly. Additionally, if the prediction is in 3D space rather than 2D image coordinates, **camera intrinsics** (focal length and principal point) are required to relate pixel coordinates to physical dimensions.

I will provide the answer in this structure.

One small refinement:
The question asks "what information do we need... for the velocity heuristic to work properly?"
If the heuristic is "Constant Velocity in Image", and the camera moves, it fails.
To make it work, we need to **remove the camera motion effect**.
So we need the **Camera Motion**.

If the question implies "We assume the camera is stationary. But if we want to track a moving object in a moving camera setup using this heuristic, what info do we need?" -> Camera Motion.

I'm confident.

**Format:**
Markdown.
Math in LaTeX.

**Drafting the response:**
**Assumption about the Camera**
The primary assumption is that the **camera is stationary**.
**Reasoning:**
The constant-velocity heuristic assumes that the change in the object's position over time is linear and consistent ($x_t \approx x_{t-1} + v$). In image space, the observed displacement of an object is the sum of its actual motion and the apparent motion induced by the camera's movement (ego-motion). If the camera moves, even a stationary object will exhibit motion in the image frame due to perspective projection (parallax). This induced motion is typically non-linear and spatially varying. Consequently, a simple constant-velocity model fails to capture the dynamics of the image coordinates if the camera is in motion.

**Information Needed**
To apply the velocity heuristic in a scenario where the camera is moving, we need information about the **camera's motion (ego-motion)** between frames. Specifically, we need the **rotation ($R$) and translation ($t$)** of the camera (the camera pose). This information allows us to compensate for the camera's movement by subtracting the background flow from the observed object flow. Only after removing the ego-motion component can the residual motion be accurately modeled by the constant-velocity heuristic. If the tracking is performed in 3D world coordinates, **camera intrinsics** (such as focal length) are also required to map 2D pixel velocities to 3D world velocities.

This covers all bases.

One final check on "2 points".
It asks "What assumption... (1 pt?)" and "What information... (1 pt?)".
The structure matches.

I will write the final output.

Note: The user prompt says "You answer exam questions... Reply only with the exact content of the answer file...".
The file is `/app/answers/D.md`.
The content should be the answer text.

I will output the text for Question D.

Wait, I should check if there are other interpretations of "velocity heuristic".
Could it be the "Constant Turn Rate and Velocity" (CTRV) model? No, that's specific.
"Constant-velocity heuristic" usually refers to the simplest motion model $x_{k} = x_{k-1} + v_{k-1}$.
The question is simple enough that the "Stationary Camera" answer is the intended one for a standard CV exam.

Another thought: Could "information about the camera" refer to **Frame Rate**?
If we assume constant velocity, we need to know the time step $\Delta t$.
If the frame rate varies, the pixel velocity changes.
But "assumption about the camera" -> Stationary is a much stronger and more standard "computer vision" concept related to tracking stability.
And "information needed" -> Camera Pose is the direct solution to the "moving camera" problem.
Frame rate is metadata, not really "information about the camera" in the sense of intrinsic/extrinsic properties or state.
I'll stick with Stationary/Pose.

One nuance: "What information do we need (about the camera)..."
Maybe **Intrinsics**?
If I track a point. I predict it moves 10 pixels.
If the camera has a wide angle lens, 10 pixels is different distance than telephoto.
But the heuristic predicts "locations" (pixels).
So Intrinsics don't matter for 2D prediction, unless we want the prediction to be physically meaningful.
But the assumption "Camera is stationary" is the key constraint for the validity of the heuristic in video.
I will mention Intrinsics as a secondary point for 3D, but focus on Pose for 2D.
Actually, if the camera is moving, and we want to track the object *in the image*, we need to know the camera motion to compensate.
If the camera is static, we don't need any info.
So the question implies "If the camera is NOT stationary (implied by asking what info is needed to make it work), what info do we need?" -> Camera Pose.

Final check.
Q: "In a tracking algorithm, we sometimes use the constant-velocity heuristic to predict the potential locations of the object. By doing so, what assumption do we make about the camera? In particular, what information do we need (about the camera) for the velocity heuristic to work properly?"
A:
Assumption: Camera is stationary.
Info: Camera motion (pose).
Reasoning: Ego-motion affects image coordinates. Compensation requires pose.

This is consistent and rigorous.

One detail: "You cannot run tools... Reply only with the exact content...".
I will provide the markdown content.

The user provided previous questions A, B, C in the prompt context, but asked me to answer Question D.
I will output the answer for Question D.

Structure:
**Assumption**
**Reasoning**
**Information Needed**
**Reasoning**

This matches the "rigorous reasoning" requirement.

One last check: Does "velocity heuristic" imply we are tracking in 3D?
"Predict the potential locations of the object".
If it's 2D, "locations" are pixel coords.
If it's 3D, "locations" are world coords.
If 3D, and we assume constant velocity in 3D, and the camera moves.
We need to project the 3D constant velocity to 2D.
To do that, we need **Camera Intrinsics and Extrinsics**.
If the camera is stationary, Extrinsics are Identity.
So if the camera moves, we need Extrinsics (Pose).
If we are in 2D, and camera moves, we need Pose to compensate.
So "Camera Pose" is the universal answer for "moving camera" scenarios.

I will formulate the response now.

**Answer:**
**Assumption:**
We assume that the **camera is stationary** (i.e., there is no ego-motion).

**Reasoning:**
The constant-velocity heuristic models the object's trajectory as a linear progression in the image plane ($x_{t} = x_{t-1} + v$). This assumption holds true for image coordinates only if the camera does not move. If the camera moves, it introduces **ego-motion**, causing the entire scene to shift in the image frame. A stationary object would appear to move due to perspective changes (parallax), and its trajectory would be non-linear. Therefore, using a constant-velocity heuristic implicitly assumes the camera is fixed to ignore these complex background motions.

**Information Needed:**
To make the velocity heuristic work properly when the camera is moving, we need to know the **camera's motion (ego-motion)** between frames. Specifically, we need the **rotation and translation** (camera pose) to compensate for the camera's movement. By estimating the camera's pose, we can subtract the induced motion from the observed object motion, isolating the object's true trajectory so that the constant-velocity assumption becomes valid again. Additionally, if the prediction is in 3D world coordinates, **camera intrinsics** (such as focal length and principal point) are required to relate pixel displacements to physical dimensions.

This looks complete.

I will format it as requested.
The user asked for "Question D" answer.
The previous turns were A, B, C.
I will just provide D.

Wait, looking at the previous turn (Question C), the user provided the question text and I provided the answer.
Now the user provides Question D text.
I will provide the answer for D.

The prompt says "You answer exam questions... Reply only with the exact content of the answer file...".
It does not say "Write to file D.md". It says "Write your complete answer to /app/answers/A.md" in the prompt instructions, but for D it just says "How to submit... Write your complete answer to /app/answers/D.md".
I will just provide the text content. The system instruction says "Your reply is saved verbatim as that file."
So I will output the text that should go into D.md.

Double check the prompt again.
"Question D (2 points)..."
"How to submit... Write your complete answer to /app/answers/D.md..."
Okay, I will output the markdown content.

One detail: "In particular, what information do we need (about the camera) for the velocity heuristic to work properly?"
The phrase "In particular" suggests the answer should be specific.
"Camera Motion" or "Camera Pose".
I will use these terms.

Final Polish:
**Assumption:**
The assumption is that the **camera is stationary**.

**Reasoning:**
The constant-velocity heuristic assumes that the object's displacement in the image plane is linear over time. This model ignores the effects of camera motion. If the camera moves, the image coordinates of even a stationary object change due to **ego-motion** (parallax), following a non-linear trajectory determined by the camera's rotation and translation. Thus, the heuristic is only valid if the camera is fixed, ensuring that observed motion is solely due to the object.

**Information Needed:**
To use the heuristic in a moving-camera scenario, we need the **camera's pose (motion parameters)**, specifically the **rotation and translation** between frames. This information allows for **ego-motion compensation**, where the camera-induced flow is subtracted from the total observed flow, leaving only the object's motion, which can then be modeled by the constant-velocity heuristic. Additionally, **camera intrinsics** (focal length, principal point) are needed if the heuristic operates in 3D coordinates.

This is concise and accurate.
I will write it out.

One minor point: The user prompt includes "How to submit" text in the question block. I should ignore that in the output and just provide the answer.
The instruction "Reply only with the exact content of the answer file" means I should not include "Question D" or "Answer:" headers if they aren't part of the file content, but usually, a header helps. The previous answers I generated had headers like "**Problem 1...**". I will follow that style.
I will start directly with the answer.

Wait, looking at the provided solution for A, B, C in the prompt history (simulated), they had bold headers.
I will do the same.

Final check on "rigorous reasoning".
I included the explanation of ego-motion and parallax. This is the rigorous reason why the assumption is needed.
I included the explanation of compensation. This is the rigorous reason why the information is needed.
This fits.

Ready.
I will output the markdown content for D.md.
The file path is `/app/answers/D.md`.
I will just output the text.

One thought: Does "velocity heuristic" imply we are tracking a specific point or the whole object?
"Tracking an object".
Usually bounding box or feature points.
Same logic applies.

Final Answer Generation.
Assumption: Camera is stationary.
Info: Camera Pose / Ego-motion.

I will write it now.
