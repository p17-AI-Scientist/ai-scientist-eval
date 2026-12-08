

Two traditional matching criteria (cost functions) used in stereo matching are **Sum of Absolute Differences (SAD)** and **Normalized Cross-Correlation (NCC)**.

### 1. Sum of Absolute Differences (SAD)

**Definition:**
SAD calculates the sum of the absolute intensity differences between corresponding pixels in the left and right image patches within a local window $W$. For a pixel $p$ in the left image with disparity $d$, the cost is defined as:
$$ C_{\text{SAD}}(p, d) = \sum_{i \in W(p)} \left| I_L(i) - I_R(i + d) \right| $$

**Reasoning:**
*   **Robustness:** Unlike Sum of Squared Differences (SSD), SAD is less sensitive to outliers (e.g., occlusions or textureless regions with noise) because it does not square the errors. Large differences do not dominate the cost function as heavily.
*   **Computational Efficiency:** It is computationally inexpensive and can be accelerated using integral images.

### 2. Normalized Cross-Correlation (NCC)

**Definition:**
NCC measures the linear correlation between the left and right image patches, normalized by their standard deviations. It is defined as:
$$ C_{\text{NCC}}(p, d) = \frac{\sum_{i \in W} (I_L(i) - \mu_L)(I_R(i+d) - \mu_R)}{\sqrt{\sum_{i \in W} (I_L(i) - \mu_L)^2} \sqrt{\sum_{i \in W} (I_R(i+d) - \mu_R)^2}} $$
where $\mu_L$ and $\mu_R$ are the mean intensities of the respective patches. The score ranges from $[-1, 1]$, where $1$ indicates perfect positive correlation.

**Reasoning:**
*   **Illumination Invariance:** NCC is invariant to linear intensity changes (affine transformations of the form $I' = aI + b$). This makes it highly robust for matching images taken under different lighting conditions or with different exposure settings, where absolute pixel intensities may differ but the structural relationship remains consistent.