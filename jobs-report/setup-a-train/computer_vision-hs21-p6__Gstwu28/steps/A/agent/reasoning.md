We need answer exam. Need exact content file. Need discuss energy E(h)=[I0(x+h)-I1(x)]^2 tracking point. Two main problems: aperture problem (1D ambiguity along edge, Hessian singular/rank deficient), and large displacement / non-convexity? Need think. Question phrasing likely from computer vision tracking lecture. "What are the two main problems with tracking a point with energy term E(h) = [I0(x+h)-I1(x)]^2? Describe scenario when each problem occurs. Characteristic of good point to track."

Energy matching template point? Tracking point via translation h minimizing squared intensity difference for a small patch? Actually E(h) = [I0(x+h)-I1(x)]^2 for a single point. Problems: (1) aperture problem: only intensity along one direction? For a single point, insufficient? Let's parse.

Maybe from lecture "Tracking" Lucas-Kanade: point tracking by minimizing E(h)= [I0(x+h)-I1(x)]^2 over h. Problems: aperture problem and drift? Hmm.

Could be from "Computer Vision" lecture on tracking, feature tracking. The energy term is for matching a single pixel, not a patch. Problems:
- Aperture problem: For points on an edge, moving along edge doesn't change intensity; cannot determine displacement along edge.
- Ambiguity / multiple matches: For points with repetitive texture? Or "occlusion"?
- Large motion: linearization/local minima; if displacement larger than a few pixels, gradient descent gets stuck, non-convex. They ask "two main problems with tracking a point with energy term" and "describe scenario when each problem occurs". Good point to track: high texture / corner with gradients in two directions (large eigenvalues of structure tensor), not on edge/uniform region.

Need know if they expect "aperture problem" and "drift" maybe? Let's infer from phrasing. E(h) = [I0(x+h) - I1(x)]^2. This is a "point" tracking? In optical flow, energy for point correspondence. Two issues: "aperture problem" and "large displacements". Good point: corner.

Let's recall common CV course (maybe ETH/UCL?). They present tracking by "registration" minimizing SSD. Problems:
1. The brightness constancy assumption fails due to lighting changes.
2. The aperture problem: cannot determine motion of edge.
But question asks characteristic of good point to track: "large gradient in both x and y" (corner). That addresses aperture problem. The two main problems might be "aperture problem" and "occlusion" or "out-of-plane rotation"? Hmm.

Let's read exact: "What are the two main problems with tracking a point with the energy term E(h) = [I_0(x+h) - I_1(x)]^2 (2 pts.)? Describe the scenario when each problem occurs (1 pt each). What is the characteristic of a good point to track (1 pt)?"

This likely from lecture where using patch? Energy term only at point x. They ask two main problems "aperture problem" and "local minima". Scenario each: aperture problem occurs when point lies on straight edge; local minimum occurs when displacement is large relative to image gradients / image patch, so linear approximation invalid and optimization stuck. Good point: corner (large gradient in two independent directions).

Alternatively two problems might be "multiple local minima" and "aperture problem". Let's examine phrase "tracking a point with the energy term E(h) = ...". Energy has one point, no window. If tracking a point using a single pixel, the energy is just difference at translated coordinate. Problem 1 aperture: no unique h because many h can match intensity (e.g. uniform region: any h gives same; edge: slide along edge). Problem 2: "not robust to illumination changes" since squared intensity difference relies on brightness constancy. Scenario: lighting changes between frames; object appearance changes. Good point: distinctive intensity pattern? But standard good point to track is corner.

Question asks "two main problems with tracking a point with the energy term..." If they wanted brightness constancy, scenario "illumination changes" and "large displacement" maybe. But "good point to track" exactly is from feature tracking: need "corner" not edge, due aperture. The two main problems likely "aperture problem" and "large motion (nonlinear optimization / local minima)" because they are inherent to point tracking. Need cover both and maybe mention brightness constancy as assumption? Since 5 points, we can include primary and note assumptions. But answer should match asked. We can answer with two: aperture problem and local minima/large displacement, and mention brightness constancy assumption as limitation maybe. To be safe, can frame two main problems as aperture problem and ambiguity/local minima? Let's think.

Maybe from a course slide: "Tracking points: Problem 1: aperture problem, Problem 2: drift." Actually drift in tracking is accumulative error if tracking over sequence. The energy term is between consecutive frames; if point has no distinctive structure, drift along edge. But "scenario when each problem occurs" for drift: over many frames errors accumulate. Characteristic good point: "corner with texture" to avoid aperture/drift. Hmm.

Let's search memory of common lecture wording: "What are the two main problems with tracking a point with the energy term E(h) = [I0(x+h)-I1(x)]^2?" Maybe from a specific exam? It sounds like a question generated from lecture on "Tracking" featuring "Kanade-Lucas-Tomasi". Terms:
- "Aperture problem": only motion perpendicular to edge is observable.
- "Occlusion": point can be occluded.
- "Drift": when tracking, errors accumulate.
Question asks "What is the characteristic of a good point to track?" That is "corner: high gradient in both directions." Main problem with using a point? "Aperture problem" and "large displacements" are solved by patch and pyramid. "Good point" is corner.

Let's define energy: E(h)=[I0(x+h)-I1(x)]^2. h is displacement minimizing intensity at x. If x is a single point, derivative: dE/dh = 2 [I0(x+h)-I1(x)] ∇I0(x+h). At h=0, Hessian ~ 2 ∇I0 ∇I0^T (rank 1), so cannot determine tangential displacement. This is aperture problem. Good point has ∇I in two directions? Wait for single point, one gradient vector gives only one direction. But for a small window/neighborhood, structure tensor H = sum ∇I∇I^T; good point has both eigenvalues large (corner). So yes.

Second problem: even for corner, E(h) is nonlinear and may have multiple local minima due to periodic/repetitive patterns or large displacement. The scenario: large motion between frames or repetitive texture; minimization falls into wrong local minimum. The linearization around current estimate only valid for small h, so large displacement fails. Good point has distinctive neighborhood (corner, not repeated) to reduce ambiguity.

Could combine: "The two main problems are the aperture problem and the local-minima/large-displacement problem (non-convexity)." Explain.

Need rigorous reasoning. Since only answer file, produce Markdown with derivations.

Let's craft final answer concise but enough. Use LaTeX. Include:
- Define tracking as minimize E over h.
- Problem 1: Aperture problem: For a region with intensity constant along one direction (edge), the energy is invariant to shifts along edge; Hessian/structure tensor singular. Scenario: point on a straight edge or homogeneous region; only normal component observable.
- Problem 2: Local minima / large displacement / nonlinearity: E(h) generally nonconvex; matching only local, gradient-based update requires small displacement. If object moves more than a few pixels or repeated texture, there are multiple comparable minima and optimizer can converge incorrectly or fail. Scenario: large inter-frame motion or repetitive pattern (also illumination changes if brightness constancy fails, but that's an assumption; maybe mention as extra).
- Good point: corner/rich texture: local patch has significant intensity variation in at least two independent directions; structure tensor has two large eigenvalues (or autocorrelation matrix well-conditioned), high gradient both x and y, not edge/uniform. Distinctive to yield unique match.

Need maybe mention brightness constancy? To be safe add note: "The model also assumes brightness constancy; if lighting changes this can violate it, but the two standard geometric issues are above." But including as third might confuse? However exam asks two main problems; extra note okay. Maybe not include extra to avoid marking? Could mention in parenthesis "apart from brightness constancy assumption."

Let's formulate exact. Need only content. Final answer in /app/answers/A.md but cannot write file, reply content. Need follow "Reply only with exact content". So final is markdown.