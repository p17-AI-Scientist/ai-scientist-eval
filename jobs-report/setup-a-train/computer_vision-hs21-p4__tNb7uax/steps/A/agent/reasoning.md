The user wants me to answer an exam question about stereo vision.
The question is: "For stereo, what are the problems when the baseline is too large or too small respectively?"

Let's recall the properties of stereo vision baselines.
Baseline: the distance between the two camera centers.

If the baseline is too small:
1. Disparity becomes very small.
2. The depth measurement becomes highly sensitive to errors in disparity estimation.
   Depth $Z \approx \frac{f \cdot B}{d}$, where $B$ is baseline, $d$ is disparity, $f$ is focal length.
   $\Delta Z \approx -\frac{f \cdot B}{d^2} \Delta d$.
   If $B$ is small, $d$ is small. For a given error in disparity $\Delta d$ (which is limited by pixel resolution, e.g., 0.5 pixels), the error in depth $\Delta Z$ becomes very large.
3. So, depth resolution is poor for distant objects.

If the baseline is too large:
1. The overlap between the two images decreases.
2. This leads to occlusions. Points visible in one camera are not visible in the other.
3. Stereo matching becomes difficult or impossible in occluded regions.
4. The epipolar geometry changes significantly, making matching harder due to large viewpoint changes (parallax), causing appearance changes (occlusions, lighting changes) between the two views.

Let's structure the answer clearly in Markdown.

Structure:
- Introduction defining baseline $B$.
- Problem when baseline is too small:
  - Low disparity values.
  - High depth uncertainty / error propagation.
  - Poor depth resolution for far objects.
- Problem when baseline is too large:
  - Reduced field of view overlap.
  - Increased occlusions.
  - Difficulty in correspondence matching due to large viewpoint changes / appearance differences.
- Conclusion / Summary.

Let's refine the math for the small baseline error:
$Z = \frac{f B}{d}$
$\frac{\partial Z}{\partial d} = -\frac{f B}{d^2} = -\frac{Z^2}{f B}$
So error in depth $\delta Z \approx \frac{Z^2}{f B} \delta d$.
If $B \to 0$, $\delta Z \to \infty$.

For large baseline:
Occlusion: points near the baseline or in front of the cameras are occluded.
Overlap: The common field of view shrinks.
Epipolar lines: The epipoles move towards the center of the image, causing high disparity values at the edges, which might exceed the search range or require careful rectification.

Let's write the response.

Drafting the content for `/app/answers/A.md`:

# Question A: Stereo Baseline Problems

In stereo vision, the baseline $B$ is the distance between the optical centers of the two cameras. The depth $Z$ of a point is estimated using the disparity $d$ via the triangulation formula:

$$ Z = \frac{f \cdot B}{d} $$

where $f$ is the focal length. The choice of baseline involves a trade-off between depth resolution and the ability to find matching features.

## 1. Problems when the baseline is too small

When the baseline is excessively small, the primary issue is **poor depth resolution** and **high depth uncertainty**, particularly for distant objects.

**Reasoning:**
1. **Small Disparity Values:** As $B$ decreases, the disparity $d$ between corresponding points decreases proportionally ($d \propto B$).
2. **Error Propagation:** The uncertainty in depth measurement $\Delta Z$ is inversely proportional to the baseline. Differentiating the depth equation with respect to disparity gives the depth error sensitivity:
   $$ \Delta Z \approx \left| \frac{\partial Z}{\partial d} \right| \Delta d = \frac{f \cdot B}{d^2} \Delta d = \frac{Z^2}{f \cdot B} \Delta d $$
   Here, $\Delta d$ represents the error in disparity estimation, which is fundamentally limited by image resolution (e.g., sub-pixel errors like 0.5 pixels).
3. **Conclusion:** As $B \to 0$, the term $\frac{Z^2}{f \cdot B}$ grows drastically. Consequently, even a tiny error in disparity estimation leads to a massive error in the reconstructed depth $Z$. This makes it impossible to accurately reconstruct the 3D structure of far-away objects.

## 2. Problems when the baseline is too large

When the baseline is excessively large, the primary issues are **loss of image overlap** and **occlusions**, which make correspondence matching difficult.

**Reasoning:**
1. **Reduced Overlap:** A large baseline results in a significant difference in the viewing angles of the two cameras. This reduces the common field of view (overlap) between the left and right images. Features present in one image may be completely absent in the other, leaving large regions where stereo matching is impossible.
2. **Occlusions:** Large baselines introduce significant parallax. Objects close to the camera may occlude background objects visible in one view but not the other. These occluded regions cannot be matched using standard left-right consistency checks.
3. **Appearance Changes:** The large viewpoint shift can cause significant changes in appearance (lighting, shading, texture visibility) between the two views, making feature matching and cost computation unreliable.
4. **Epipolar Geometry:** The epipoles may move into the image plane, causing the epipolar lines to curve or the search range for disparities to become extremely large and asymmetric, complicating the matching algorithm.

## Summary

- **Too Small Baseline:** Low disparity $\rightarrow$ High depth error / poor depth resolution for far distances.
- **Too Large Baseline:** Low overlap / high occlusion $\rightarrow$ Difficulty finding correspondences / reduced reconstruction coverage.

This covers the requirements. I will format it exactly as requested.
No markdown code blocks for the whole thing, just the raw text that goes into the file. Wait, the prompt says "Write your complete answer to `/app/answers/A.md` in Markdown". I will output the markdown content.

Check constraints: "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for".

I will output the markdown text directly.

```markdown
# Question A: Stereo Baseline Problems

In stereo vision, the baseline $B$ is the distance between the optical centers of the two cameras. The depth $Z$ of a 3D point is recovered via triangulation based on the disparity $d$ (the horizontal pixel shift between corresponding points) using the formula:

$$ Z = \frac{f \cdot B}{d} $$

where $f$ is the camera focal length. Selecting the baseline involves a critical trade-off between depth precision and the availability of matching features.

## 1. Problems when the baseline is too small

The primary problem with a small baseline is **high depth uncertainty** and **poor depth resolution**, especially for distant objects.

### Reasoning
1. **Small Disparities:** Since disparity is proportional to the baseline ($d = \frac{f \cdot B}{Z}$), a small baseline results in very small disparity values.
2. **Error Propagation:** The accuracy of depth estimation depends heavily on the ability to measure disparity precisely. The error in depth $\Delta Z$ resulting from a disparity error $\Delta d$ (e.g., limited by pixel resolution) is derived by differentiating the depth equation:
   $$ \Delta Z \approx \left| \frac{\partial Z}{\partial d} \right| \Delta d = \frac{f \cdot B}{d^2} \Delta d $$
   Substituting $d = \frac{f \cdot B}{Z}$, we get:
   $$ \Delta Z \approx \frac{Z^2}{f \cdot B} \Delta d $$
   This shows that the depth error is inversely proportional to the baseline $B$. As $B$ becomes very small, the term $\frac{Z^2}{f \cdot B}$ becomes very large.
3. **Conclusion:** Even a sub-pixel error in disparity estimation leads to a massive error in the calculated depth $Z$. Consequently, stereo systems with small baselines cannot accurately reconstruct the 3D structure of far-away objects.

## 2. Problems when the baseline is too large

The primary problems with a large baseline are **reduced image overlap** and **severe occlusions**, which make correspondence matching difficult or impossible in many regions.

### Reasoning
1. **Reduced Overlap:** A large baseline implies a significant separation between camera viewpoints. This causes the fields of view of the two cameras to diverge, significantly reducing the common overlap area. Features that are visible in one image may be completely outside the frame of the other.
2. **Occlusions:** Large baseline parallax causes significant viewpoint changes. Objects close to the cameras can occlude background regions that are visible in one view but not the other. These occluded areas result in missing depth data and violate the uniqueness and ordering constraints used in stereo matching.
3. **Appearance Changes:** The large change in viewpoint can lead to significant changes in lighting, shading, and texture appearance between the left and right images, making standard photometric matching costs (like Sum of Absolute Differences) unreliable.
4. **Epipolar Geometry Constraints:** The epipoles move inward towards the center of the image, and the disparity range required for matching increases dramatically. This can make the search space for correspondences computationally expensive and prone to false matches.

## Summary

- **Baseline too small:** Low disparity $\implies$ High depth error $\Delta Z$, poor resolution for far objects.
- **Baseline too large:** Low overlap / high occlusion $\implies$ Missing correspondences, reduced reconstruction coverage.
```

This looks solid and rigorous. I'll provide exactly this text.
Wait, "Reply only with the exact content of the answer file". I will provide just the markdown text.
No extra conversational filler.
I'll double check the math.
Z = fB/d
dZ/dd = -fB/d^2
Delta Z = fB/d^2 * Delta d
Since d = fB/Z, d^2 = f^2 B^2 / Z^2
Delta Z = fB / (f^2 B^2 / Z^2) * Delta d = (fB * Z^2) / (f^2 B^2) * Delta d = Z^2 / (fB) * Delta d.
Correct.
The explanation is accurate for a university-level computer vision exam.
I'm ready.
