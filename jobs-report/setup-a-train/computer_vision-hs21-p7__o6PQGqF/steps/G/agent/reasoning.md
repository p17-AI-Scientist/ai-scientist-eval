The user wants an answer to Question G of a Computer Vision exam.
Question G: What is the main disadvantage of algebraic errors compared to geometric errors?

Key concepts:
- Algebraic error: e.g., $\mathbf{x}^\top E \mathbf{x}'$, reprojection error in pixel coordinates (algebraic distance).
- Geometric error: e.g., distance from a point to the epipolar line, geometric reprojection error (Euclidean distance in 3D or 2D).
- Disadvantage of algebraic errors:
  - They are not scale-invariant in the same way (though homogeneous coordinates handle this somewhat).
  - They are biased by the measurement noise distribution (assuming Gaussian noise, minimizing algebraic error is not Maximum Likelihood Estimation).
  - They don't correspond to a physical distance in the image or 3D space.
  - They are not metrically meaningful.
  - Minimizing algebraic error can give biased estimates, especially when the points are far from the origin in normalized coordinates.
  - Geometric errors (like Sampson distance or geometric reprojection error) have a direct geometric interpretation and are statistically sound (MLE under Gaussian noise).

Main disadvantage: Algebraic errors are not true distances and are sensitive to the scale and position of the points in homogeneous coordinates, leading to biased estimates. They do not correspond to a physical metric distance. Geometric errors, on the other hand, represent actual Euclidean distances.

Let's formulate the answer rigorously.
1. Definition/Context: Algebraic error (e.g., $d_A = |\mathbf{x}_2^\top E \mathbf{x}_1|$) vs Geometric error (e.g., distance from $\mathbf{x}_2$ to epipolar line $l_2 = E\mathbf{x}_1$).
2. Disadvantage: Algebraic errors do not correspond to physical distances in the image or 3D space. They are sensitive to the scale and normalization of the homogeneous coordinates.
3. Statistical interpretation: Minimizing algebraic error is generally not equivalent to Maximum Likelihood Estimation (MLE) for the underlying Gaussian noise model. Geometric errors (like Sampson distance) are closer to MLE and provide statistically consistent estimates.
4. Conclusion: The main disadvantage is the lack of metric/geometric meaning and the resulting bias in parameter estimation.

I will structure the answer clearly as requested.
- State the main disadvantage clearly.
- Explain why (sensitivity to scale/position, lack of metric meaning, bias).
- Contrast with geometric errors.

Draft:
The main disadvantage of algebraic errors (such as $\mathbf{x}_2^\top E \mathbf{x}_1$ or $\mathbf{x}_2^\top F \mathbf{x}_1$) compared to geometric errors (such as the orthogonal distance from a point to its epipolar line) is that **algebraic errors lack a direct metric or geometric interpretation**.

Specifically:
1. **Sensitivity to Scale and Position:** Algebraic errors depend heavily on the scale and the choice of origin in the homogeneous coordinate system. For example, points far from the origin will naturally yield larger algebraic errors even if their geometric accuracy is high. This often necessitates pre-processing steps like H-normalization to prevent bias.
2. **Statistical Bias:** Geometric errors correspond to actual Euclidean distances in the image or 3D space. Under the assumption of additive Gaussian noise in image coordinates, minimizing algebraic error is generally **not** equivalent to Maximum Likelihood Estimation (MLE). Consequently, optimization algorithms minimizing algebraic error often yield biased parameter estimates. Geometric errors (or approximations like the Sampson distance) are statistically sound and lead to consistent estimates.

Therefore, algebraic errors are primarily useful for initial solutions or closed-form linear estimators, but geometric errors are required for accurate, non-linear optimization.

Check constraints: "Write your complete answer to `/app/answers/G.md` in Markdown... Give rigorous reasoning for each claim... Only this file is graded."
The prompt asks for just the answer text. I will output it directly.
The answer matches standard CV theory (Hartley & Zisserman).
I will format it nicely.
Ready. 
Output matches the draft.✅
Proceeds. 
Output Generation. 
(Self-Correction/Refinement during thought)
Is there a more concise "main" disadvantage? Usually, it's that algebraic error is not a true distance and is biased/scale-dependent. I'll stick to that.
The prompt asks for "What is the main disadvantage...".
I will state it clearly.
Structure:
- Direct answer.
- Explanation of scale/position dependence.
- Explanation of statistical bias/MLE connection.
- Conclusion.
All good. 
Output matches response. 
Proceeds. 
[Output Generation] -> `The main disadvantage of algebraic errors...` etc. 
Done. 
[Final Check of the Prompt] "Only this file is graded." -> I will just provide the markdown content.
Everything looks solid. 
Proceeds. 
`
The main disadvantage of algebraic errors (e.g., $\mathbf{x}_2^\top F \mathbf{x}_1$) compared to geometric errors (e.g., the orthogonal distance from a point to its epipolar line) is that **algebraic errors lack a direct metric interpretation and are highly sensitive to the scale and position of the points in homogeneous coordinates**.

This leads to two critical issues:
1. **Lack of Metric Meaning:** Algebraic errors do not correspond to actual physical distances in the image or 3D space. A large algebraic value does not necessarily imply a large geometric deviation, and vice versa. 
2. **Statistical Bias:** Under the standard assumption of Gaussian image noise, minimizing algebraic error is **not equivalent to Maximum Likelihood Estimation (MLE)**. Because the algebraic cost function is not invariant to the scaling of homogeneous coordinates, it heavily weights points based on their distance from the image origin. This typically results in biased parameter estimates, especially for points far from the principal point.

Geometric errors, by contrast, represent true Euclidean distances and minimize the actual noise in the measurements, making them statistically sound and consistent for non-linear optimization. Algebraic errors are therefore best suited only for linear closed-form estimators (e.g., the 8-point algorithm), while geometric errors are required for accurate final refinement.
`
Matches requirements. Output matches exactly. 
Proceeds. 
[Output Generation] (matches the refined text)
Done. 
(Self-Correction/Verification during generation prep)
The prompt says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for".
I will output just the markdown text.
All good. 
Proceeds. 
[Final Output Generation] -> *Proceeds*
