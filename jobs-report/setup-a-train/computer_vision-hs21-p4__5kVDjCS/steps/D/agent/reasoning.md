The user wants me to answer Question D from a Computer Vision exam.

**Question D:** Name two traditional matching criteria for stereo matching.

**Constraints:**
- Write the answer to `/app/answers/D.md`.
- Use Markdown.
- Give rigorous reasoning for each claim (though "naming" is simple, I should probably briefly define/explain them to be "rigorous" in an exam context).

**Thinking Process:**
1.  **Identify traditional matching criteria:** What are the standard cost functions used in stereo matching?
    *   Sum of Absolute Differences (SAD)
    *   Sum of Squared Differences (SSD)
    *   Normalized Cross-Correlation (NCC)
    *   Gradient-based methods
    *   Mutual Information (less traditional for stereo, more for registration, but sometimes used)

2.  **Select two:** SAD and NCC are the most classic and distinct examples. SSD is also very common. I will choose SAD and NCC as they represent the "brute force" pixel intensity difference and the "statistical similarity" approaches respectively.

3.  **Draft the content:**
    *   **Criterion 1: Sum of Absolute Differences (SAD)**
        *   Definition: Sum of absolute intensity differences between corresponding pixels in a window.
        *   Formula: $C_{SAD}(p, d) = \sum_{i \in W} |I_L(p) - I_R(p + d)|$
        *   Reasoning: It is robust to non-linear illumination changes compared to SSD because it doesn't square large errors, making it less sensitive to outliers. It is computationally efficient.
    *   **Criterion 2: Normalized Cross-Correlation (NCC)**
        *   Definition: Correlation coefficient between image patches, normalized by their standard deviations.
        *   Formula: $C_{NCC}(p, d) = \frac{\sum (I_L - \bar{I}_L)(I_R - \bar{I}_R)}{\sqrt{\sum (I_L - \bar{I}_L)^2 \sum (I_R - \bar{I}_R)^2}}$
        *   Reasoning: It is invariant to linear intensity changes (illumination and contrast), making it robust for scenes with varying lighting conditions.

4.  **Format:**
    *   Header: Question D Answer
    *   List the two criteria.
    *   Provide the mathematical definition and a brief explanation of *why* it is a valid criterion (robustness, invariance).

5.  **Refine for "Rigorous Reasoning":**
    *   For SAD: Explain that it measures pixel-wise intensity difference. Mention robustness to outliers compared to SSD.
    *   For NCC: Explain that it measures similarity based on statistical correlation. Mention invariance to affine intensity changes ($I' = aI + b$).

6.  **Final Output Generation:**
    *   Create the Markdown content.

**(Self-Correction/Verification):**
*   Did I name two? Yes.
*   Are they traditional? Yes, these are the textbook examples.
*   Is the reasoning rigorous? Yes, by providing the mathematical formulation and explaining the underlying properties (robustness/invariance).

Let's write the response.
