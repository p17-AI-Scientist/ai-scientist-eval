The user wants an answer to Question G of a Computer Vision exam.
Question G asks: "What is the main disadvantage of algebraic errors compared to geometric errors?"
This is a theoretical question.

Key concepts:
Algebraic errors (e.g., Sampson distance, 8-point algorithm cost function $\sum (\mathbf{x}_2^T F \mathbf{x}_1)^2$) vs. Geometric errors (e.g., reprojection error, geometric distance from point to epipolar line).

Main disadvantages of algebraic errors:
1. Non-geometric interpretation: They don't represent a direct geometric quantity like distance.
2. Bias/Sensitivity to outliers/low depth: They can be heavily biased by points close to the epipoles or with low depth (large normalized coordinates). The algebraic error can be large for points near the epipoles even if the geometric distance is small, or vice versa depending on formulation, but typically algebraic errors are not scaled by the geometry of the scene.
3. Suboptimal estimation: Minimizing algebraic error does not correspond to Maximum Likelihood Estimation under Gaussian noise on image coordinates, whereas minimizing geometric distance does.

Let's refine the "main" disadvantage. Usually, the fact that they are not true geometric distances and thus can give poor results (bias) is cited. Specifically, they are not invariant to scaling of the image coordinates, or they can be dominated by points close to the epipoles.

Let's write a concise, rigorous answer.

Disadvantage:
Algebraic errors lack a direct geometric interpretation and can be heavily biased by the geometry of the points themselves. For example, the standard algebraic error $\sum (\mathbf{x}_i^T F \mathbf{x}_i)^2$ is not a true metric of the perpendicular distance from the point to the epipolar line. It can become arbitrarily large for points close to the epipoles or points with large normalized coordinates, leading to biased estimates of the Fundamental matrix, especially in the presence of outliers or low-depth points. Geometric errors (like the symmetric geometric distance) provide a direct measure of the perpendicular distance in the image plane, leading to more robust and statistically sound estimators (e.g., under Gaussian noise).

I should formulate this clearly.
1. Lack of direct geometric meaning.
2. Sensitivity to outlier points (points near epipoles or with large coordinates).
3. Not optimal for MLE.

Let's draft the response.
**Answer to Question G**

The main disadvantage of algebraic errors (such as minimizing $\sum (\mathbf{x}_2^\top F \mathbf{x}_1)^2$) compared to geometric errors is that they **lack a direct geometric interpretation and can be severely biased by the distribution of the points**.

Specifically:
1. **Not a true distance**: Algebraic errors do not measure the actual perpendicular distance from a point to the epipolar line. As a result, minimizing them does not correspond to a Maximum Likelihood Estimator (MLE) under standard Gaussian noise assumptions on the image coordinates.
2. **Sensitivity to geometry**: Algebraic errors can be disproportionately large for points located near the epipoles or points with large normalized coordinates (low depth). This can cause the estimation to be dominated by a few such points, leading to a biased and less accurate estimate of the Fundamental matrix.

In contrast, geometric errors (e.g., the symmetric geometric reprojection error) represent the actual Euclidean distance in the image plane, providing a more robust and statistically consistent measure for model fitting.

This covers the key points. I will format it in Markdown as requested.
I will double check the question: "What is the main disadvantage of algebraic errors compared to geometric errors?"
The answer focuses on bias and lack of geometric interpretation. This is standard computer vision curriculum (e.g., Hartley & Zisserman).

Let's refine the text to be precise.
"Algebraic error" usually refers to the cost function $\sum ( \mathbf{x}'^T F \mathbf{x} )^2$.
"Geometric error" refers to reprojection error or geometric distance to epipolar line.

The answer is solid. I will generate the Markdown file content.
No special constraints other than Markdown/LaTeX.
The output should be just the answer content for `/app/answers/G.md`.
I will write it out now.
End of thought process.
