The user wants to know the relationship between the Fundamental Matrix $F$ and the Essential Matrix $E$, the formula, and the explanation of the difference.

1.  **Formula**: The relationship is $F = K^{-\top} E K^{-1}$.
2.  **Difference**:
    *   **Coordinate Systems**: $E$ operates on normalized image coordinates (where the principal point is at the origin and focal length is 1), while $F$ operates on pixel coordinates (image space).
    *   **Intrinsics**: $E$ assumes known intrinsic parameters (or normalized coordinates), capturing only the relative rotation and translation (up to scale). $F$ encapsulates both the intrinsic parameters and the relative pose, operating directly on raw pixel data.
    *   **Scale**: The Essential matrix is defined up to scale (though its singular values are usually constrained to $1, 1, 0$). The Fundamental matrix is also defined up to scale but has 7 degrees of freedom (assuming normalized image coordinates, it has 5 degrees of freedom).

Let's structure the answer clearly.

**Formula**:
$$ F = K^{-\top} E K^{-1} $$

**Explanation of Difference**:
- **Domain**: $E$ relates normalized image coordinates (or coordinates where the camera matrix is $[I|0]$ and $[R|t]$), while $F$ relates raw pixel coordinates.
- **Intrinsic Parameters**: $E$ is independent of intrinsic parameters (or assumes they are identity). $F$ depends on intrinsic parameters.
- **Degrees of Freedom**: $E$ has 5 degrees of freedom (3 for rotation, 2 for translation direction). $F$ has 7 degrees of freedom (8 - 1 scale constraint, minus 2 from intrinsic calibration if calibrated).

Let's refine the explanation for the context of the exam.
- The Essential Matrix $E$ is defined for calibrated cameras. It encodes the relative rotation $R$ and translation $t$ (up to scale) between two views. It operates on normalized image coordinates $\mathbf{x} = K^{-1} \mathbf{x}_{pixel}$.
- The Fundamental Matrix $F$ is defined for uncalibrated cameras. It relates corresponding points directly in pixel coordinates. It satisfies $\mathbf{x}_{pixel, 2}^\top F \mathbf{x}_{pixel, 1} = 0$.
- The relationship is derived by substituting $\mathbf{x}_{pixel} = K \mathbf{x}_{normalized}$ into the epipolar constraint for $E$: $\mathbf{x}_{normalized, 2}^\top E \mathbf{x}_{normalized, 1} = 0$.
  $(K^{-1} \mathbf{x}_{pixel, 2})^\top E (K^{-1} \mathbf{x}_{pixel, 1}) = 0$
  $\mathbf{x}_{pixel, 2}^\top (K^{-\top} E K^{-1}) \mathbf{x}_{pixel, 1} = 0$
  Thus, $F = K^{-\top} E K^{-1}$.

The prompt asks for "rigorous reasoning".

Answer structure:
1. Formula: $F = K^{-\top} E K^{-1}$.
2. Derivation/Reasoning: Start with the epipolar constraint for normalized coordinates using $E$. Substitute normalized coordinates with pixel coordinates using $K$.
3. Differences:
    - Coordinate space (pixel vs normalized).
    - Dependence on intrinsics ($F$ depends on $K$, $E$ does not/is independent).
    - Use case (uncalibrated vs calibrated).

Let's write it out.

**Formula**:
$$ F = K^{-\top} E K^{-1} $$

**Explanation**:
The Essential Matrix $E$ and Fundamental Matrix $F$ both describe the epipolar geometry between two views, satisfying the epipolar constraint $\mathbf{x}'^\top M \mathbf{x} = 0$ for corresponding points. However, they operate in different coordinate systems and have different dependencies.

1.  **Coordinate Systems**:
    *   The **Essential Matrix** $E$ is defined for **calibrated** cameras. It operates on **normalized image coordinates** (where the principal point is at the origin and the focal length is normalized to 1). The constraint is $\mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0$.
    *   The **Fundamental Matrix** $F$ is defined for **uncalibrated** cameras. It operates directly on **pixel coordinates** (image coordinates). The constraint is $\mathbf{x}_{2, \text{pixel}}^\top F \mathbf{x}_{1, \text{pixel}} = 0$.

2.  **Relationship Derivation**:
    The relationship between normalized coordinates $\mathbf{x}$ and pixel coordinates $\mathbf{x}_{\text{pixel}}$ is given by the intrinsic matrix $K$:
    $$ \mathbf{x}_{\text{pixel}} = K \mathbf{x} \implies \mathbf{x} = K^{-1} \mathbf{x}_{\text{pixel}} $$
    Substituting this into the epipolar constraint for $E$:
    $$ (K^{-1} \mathbf{x}_{2, \text{pixel}})^\top E (K^{-1} \mathbf{x}_{1, \text{pixel}}) = 0 $$
    $$ \mathbf{x}_{2, \text{pixel}}^\top (K^{-\top} E K^{-1}) \mathbf{x}_{1, \text{pixel}} = 0 $$
    Comparing this to the constraint for $F$, we identify the relationship:
    $$ F = K^{-\top} E K^{-1} $$

3.  **Key Differences**:
    *   **Intrinsic Dependence**: $F$ depends on the camera intrinsics ($K$), whereas $E$ is independent of intrinsics (or assumes identity).
    *   **Degrees of Freedom**: $E$ has 5 degrees of freedom (3 for rotation, 2 for translation direction). $F$ has 7 degrees of freedom (defined up to scale, with rank 2 constraint).
    *   **Application**: $E$ is used when camera calibration is known, allowing for geometric reconstruction (triangulation). $F$ is used when calibration is unknown, allowing for the estimation of epipolar lines and correspondence verification in pixel space.

This covers all points required.

Double check the math notation.
$K^{-\top}$ is standard notation for $(K^{-1})^\top$ or $(K^\top)^{-1}$.
The question asks for the formula and explanation.

Final check of the steps.
- Formula: $F = K^{-\top} E K^{-1}$. Correct.
- Difference: Coordinate systems (pixel vs normalized), intrinsic dependence. Correct.

The answer should be concise but rigorous.

One detail: in the prompt, the images are given as $I_1, I_2$ with keypoints.
The question is general about the relation, not asking to compute F for this specific scene (though one could). It asks "How is the Fundamental Matrix F related to the Essential Matrix? Give the formula and explain the difference". So the general formula is expected.

I will formulate the response now.

**Answer Draft:**
The relationship between the Fundamental Matrix $F$ and the Essential Matrix $E$ is given by:
$$ F = K^{-\top} E K^{-1} $$
where $K$ is the intrinsic matrix of the camera.

**Explanation:**
1.  **Coordinate Systems**: The Essential Matrix $E$ is defined for calibrated cameras and relates **normalized image coordinates** (where the camera principal point is at the origin and focal length is 1). The Fundamental Matrix $F$ relates **pixel coordinates** directly.
2.  **Derivation**: Let $\mathbf{x}_1$ and $\mathbf{x}_2$ be normalized coordinates and $\mathbf{u}_1$ and $\mathbf{u}_2$ be pixel coordinates. The relationship is $\mathbf{u} = K \mathbf{x}$. The epipolar constraint for $E$ is $\mathbf{x}_2^\top E \mathbf{x}_1 = 0$. Substituting $\mathbf{x} = K^{-1} \mathbf{u}$, we get $(K^{-1}\mathbf{u}_2)^\top E (K^{-1}\mathbf{u}_1) = 0 \implies \mathbf{u}_2^\top (K^{-\top} E K^{-1}) \mathbf{u}_1 = 0$. By definition of $F$ ($\mathbf{u}_2^\top F \mathbf{u}_1 = 0$), we have $F = K^{-\top} E K^{-1}$.
3.  **Differences**:
    *   **Intrinsics**: $F$ incorporates the camera intrinsics ($K$), while $E$ assumes them to be identity (or normalized coordinates).
    *   **Degrees of Freedom**: $E$ has 5 degrees of freedom (rotation + translation direction), while $F$ has 7 degrees of freedom (general projective transform constrained by rank 2 and null space).
    *   **Usage**: $E$ is used in structure from motion with known calibration. $F$ is used for uncalibrated reconstruction or stereo matching verification when intrinsics are unknown.

This looks complete.

Wait, check the prompt details again.
"Question C (3 points)"
"Give the formula and explain the difference between the two matrices."

The prompt doesn't ask to compute F for the specific scene (which would be a separate question). It asks for the general relationship.
However, sometimes in exams, "How is F related to E" implies the general theory.
I will stick to the general theory.

One small check: Is there any ambiguity about "difference"?
Usually, it refers to:
- Domain (pixel vs normalized).
- Calibration dependence.
- DOF.

I will write the solution clearly.

To calculate F for this specific scene (just in case, though not explicitly asked in C, but good to have in mind):
$E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix}$
$K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$
$K^{-\top} = K^{-1}$ (since K is diagonal-ish? No, K is upper triangular, so K-inverse is upper triangular. K is symmetric here? No. $K = \begin{bmatrix} f & 0 & cx \\ 0 & f & cy \\ 0 & 0 & 1 \end{bmatrix}$. $K^T = \begin{bmatrix} f & 0 & 0 \\ 0 & f & 0 \\ cx & cy & 1 \end{bmatrix}$. They are not symmetric. So $K^{-\top} \neq K^{-1}$.)
Actually $K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$.
$K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$.
$K^{-\top} = (K^{-1})^T = \begin{bmatrix} 1/200 & 0 & 0 \\ 0 & 1/200 & 0 \\ -2 & -1.5 & 1 \end{bmatrix}$.

But the question C doesn't ask for the numerical value. Just the formula and explanation.
"Give the formula and explain the difference between the two matrices."
Okay, I will provide the general formula and explanation.

If the question implied "For the scene described, how is F related to E (i.e. compute F)", it would usually say "Compute the Fundamental Matrix F".
"How is the Fundamental Matrix F related to the Essential Matrix?" is a theoretical question.
I will provide the theoretical answer.

Wait, looking at the previous questions:
A: Compute E.
B: Write K.
C: How is F related to E? Give formula and explain difference.
D (likely next): Compute F? Or something else.

The prompt stops at C.
I will answer C.

Final plan:
1. State formula: $F = K^{-\top} E K^{-1}$.
2. Explain derivation briefly to show rigorous reasoning.
3. List differences: Coordinates (pixel vs normalized), Calibration (intrinsics vs no intrinsics), DOF (7 vs 5).

Ready to write.
I need to make sure I don't calculate F unless asked. The question says "Give the formula and explain the difference". It does not say "Compute F".

One nuance: The question asks "How is the Fundamental Matrix F related to the Essential Matrix?".
It could be interpreted as "What is the relationship between the epipolar lines defined by F and E?".
But "Give the formula" strongly points to $F = K^{-\top} E K^{-1}$.

I will stick to the standard definition.

Structure of the output:
**Formula:**
$$ F = K^{-\top} E K^{-1} $$

**Explanation:**
[Reasoning]
[Differences]

This fits the "rigorous reasoning" requirement.

One more check on the matrix multiplication for $K^{-\top} E K^{-1}$.
$F_{ij} = \sum_{k,l} (K^{-1})_{ki} E_{kl} (K^{-1})_{jl}$.
This is the standard conversion.

The text should be self-contained.

The prompt asks for "rigorous reasoning for each claim".
Claim 1: Formula is $F = K^{-\top} E K^{-1}$.
Reasoning: Epipolar constraint $\mathbf{x}_2^\top E \mathbf{x}_1 = 0$ holds for normalized coordinates. $\mathbf{x} = K^{-1} \mathbf{u}$. Substitution yields $\mathbf{u}_2^\top (K^{-\top} E K^{-1}) \mathbf{u}_1 = 0$. Since $\mathbf{u}_2^\top F \mathbf{u}_1 = 0$, the term in the middle must be $F$.

Claim 2: Difference in coordinates.
Reasoning: $E$ is defined in normalized space (infinite plane before projection), $F$ is defined in image plane (pixels).

Claim 3: Difference in calibration.
Reasoning: $E$ is intrinsic-agnostic (or assumes identity), $F$ absorbs intrinsics.

This is sufficient.

I will write the solution now.
The prompt asks to write the complete answer to `/app/answers/C.md`.
I will output the content of that file.

One detail: $C_1$ is at origin, $C_2$ is at translation $t$.
This is consistent with standard definitions.

The answer will be in Markdown.

```markdown
## Relationship between Fundamental and Essential Matrices

### Formula
The Fundamental Matrix $F$ is related to the Essential Matrix $E$ by the following equation involving the intrinsic parameter matrix $K$:

$$ F = K^{-\top} E K^{-1} $$

### Explanation and Difference
The Essential Matrix $E$ and the Fundamental Matrix $F$ both encode the epipolar geometry between two views, satisfying the epipolar constraint $\mathbf{x}'^\top M \mathbf{x} = 0$ for corresponding points. However, they differ in their domain of operation and dependency on camera calibration.

1.  **Coordinate Systems**:
    *   The **Essential Matrix** $E$ operates on **normalized image coordinates**. These are coordinates in a virtual camera plane where the principal point is at the origin $(0,0)$ and the focal length is normalized to $1$. The epipolar constraint is $\mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0$.
    *   The **Fundamental Matrix** $F$ operates on **pixel coordinates** (raw image coordinates). The epipolar constraint is $\mathbf{x}_{2, \text{pixel}}^\top F \mathbf{x}_{1, \text{pixel}} = 0$.

2.  **Derivation of the Formula**:
    Let $\mathbf{x}$ be a point in normalized coordinates and $\mathbf{u}$ be the corresponding point in pixel coordinates. The relationship is defined by the intrinsic matrix $K$:
    $$ \mathbf{u} = K \mathbf{x} \implies \mathbf{x} = K^{-1} \mathbf{u} $$
    Substituting this into the Essential Matrix constraint:
    $$ \mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0 $$
    $$ (K^{-1} \mathbf{u}_{2})^\top E (K^{-1} \mathbf{u}_{1}) = 0 $$
    $$ \mathbf{u}_{2}^\top (K^{-\top} E K^{-1}) \mathbf{u}_{1} = 0 $$
    Comparing this to the Fundamental Matrix constraint ($\mathbf{u}_{2}^\top F \mathbf{u}_{1} = 0$), we identify:
    $$ F = K^{-\top} E K^{-1} $$

3.  **Key Differences**:
    *   **Intrinsic Dependence**: $F$ depends on the camera intrinsics ($K$), whereas $E$ is independent of intrinsics (it assumes normalized coordinates).
    *   **Degrees of Freedom**: $E$ has 5 degrees of freedom (3 for rotation, 2 for the direction of translation). $F$ has 7 degrees of freedom (defined up to scale, with the constraint that it has rank 2).
    *   **Application**: $E$ is used when camera parameters are known (calibrated stereo). $F$ is used when camera parameters are unknown (uncalibrated stereo) or when working directly with pixel data without normalizing.
```

This looks solid. I will format it properly.
The user wants the answer to `/app/answers/C.md`.
I will provide the text that goes into that file.

Double check the prompt: "Only this file is graded."
So I should provide the markdown content.

Is there any ambiguity about "Give the formula"?
It usually means the equation linking them.
"Explain the difference" -> Domain, Calibration, DOF.

I'm confident.

Final check on the notation $K^{-\top}$.
It means $(K^{-1})^\top$.
Sometimes written as $(K^\top)^{-1}$. Both are the same.
I will use $K^{-\top}$ as it is standard in computer vision literature (e.g., Hartley & Zisserman).

The question asks for "rigorous reasoning".
The substitution argument is the rigorous reasoning.
I have included it.

The answer is ready.
