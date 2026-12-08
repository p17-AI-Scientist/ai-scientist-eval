For each pixel \(\mathbf p=(x,y)\) in the rectified left image, stereo matching evaluates a similarity cost such as SSD or SAD over a local window \(W\):

\[
C(x,y,d)=
\sum_{(u,v)\in W}
\rho\!\left(I_L(x+u,y+v),\,I_R(x+u-d,y+v)\right),
\]

where \(d\) is the candidate disparity. The disparity is chosen as the \(d\) minimizing \(C\).

## Problem if the window is too small

If the matching window is too small, it contains too few pixels and too little intensity variation. Then:

- **The matching cost is poorly conditioned.** Many candidate disparities give nearly the same cost, so the minimum is flat and the estimated disparity is unstable.
- **Noise dominates.** A few noisy or slightly different pixel values can change the chosen match. The estimate is not robust to image noise, sampling, or photometric differences.
- **The aperture problem appears.** A small window may see only a locally uniform edge or a 1D structure, so motion/disparity along the edge is ambiguous. Only the component perpendicular to the edge is well constrained.
- **Repeated or textureless patterns cause false matches.** In textureless regions, small windows look identical at many disparities, so the correspondence is highly ambiguous.

Thus, a too-small window gives low discriminability and unreliable disparities, especially in low-texture regions.

## What to do for textureless, ambiguous regions

For textureless regions, the window should aggregate more evidence. In practice one can:

- **Increase the window size** so that it includes surrounding textured structure. A larger support region gives a more distinctive cost and reduces ambiguity.
- **Use an adaptive window** whose size or shape is chosen according to local texture, for example growing the window until it contains sufficient intensity variation.
- **Use adaptive weights or segmentation-based aggregation**, so that pixels likely belonging to the same surface contribute more, while pixels across depth discontinuities contribute less.
- **Use multi-scale or coarse-to-fine matching**, where larger windows at coarse scales resolve ambiguity and smaller windows refine the disparity.
- **Add a smoothness/regularization prior or global optimization**, such as dynamic programming, graph cuts, or semi-global matching, so that textureless regions inherit disparity from nearby reliable pixels.

The trade-off is that an excessively large window can cross object boundaries and mix different depths, causing disparity bleeding and blurred depth discontinuities. Therefore, the window should be enlarged adaptively, not blindly: large enough to capture texture, but shaped or weighted to respect depth discontinuities.
