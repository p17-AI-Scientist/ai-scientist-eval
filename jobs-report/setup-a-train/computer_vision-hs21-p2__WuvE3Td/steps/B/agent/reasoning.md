Here's a thinking process:

1.  **Analyze User Input:**
   - **Topic:** Deep Learning (Computer Vision exam)
   - **Question B (3 points):** Name two well-known non-linear activation functions. Give their mathematical definition with respect to input $x \in \mathbb{R}$. Plot their rough shape between -10 and 10 (text only, describe shape, give table, or ASCII art).
   - **Format:** Markdown, LaTeX/Unicode math allowed. Rigorous reasoning/exam style. Save to `/app/answers/B.md`.
   - **Constraint:** Only output the exact content for the answer file.

2.  **Identify Key Requirements:**
   - Name two non-linear activation functions.
   - Provide mathematical definitions for $x \in \mathbb{R}$.
   - Describe/plot their shape between -10 and 10 (using ASCII art or description).
   - Format as Markdown.
   - Maintain academic/exam tone with rigorous reasoning.

3.  **Select Activation Functions:**
   - Sigmoid (Logistic)
   - ReLU (Rectified Linear Unit)
   - Tanh is also good. I'll go with Sigmoid and ReLU as they are the most standard and well-known.

4.  **Draft - Function 1: Sigmoid**
   - Definition: $\sigma(x) = \frac{1}{1 + e^{-x}}$
   - Properties/Shape: S-shaped (sigmoidal). As $x \to -\infty$, $\sigma(x) \to 0$. As $x \to \infty$, $\sigma(x) \to 1$. Inflection point at $(0, 0.5)$. Strictly increasing. Smooth and differentiable everywhere.
   - ASCII/Description for -10 to 10: I'll provide a brief description and a simple ASCII plot.

5.  **Draft - Function 2: ReLU**
   - Definition: $\text{ReLU}(x) = \max(0, x) = \begin{cases} 0 & \text{if } x < 0 \\ x & \text{if } x \geq 0 \end{cases}$
   - Properties/Shape: Piecewise linear. Flat zero for negative $x$, linear with slope 1 for positive $x$. Non-differentiable at $x=0$ (subgradient used in practice).
   - ASCII/Description for -10 to 10: Simple "L" shape rotated.

6.  **Structure the Answer:**
   - Heading for Question B
   - Section for Activation Function 1 (Sigmoid)
     - Name
     - Mathematical Definition
     - Shape/Plot description & ASCII
   - Section for Activation Function 2 (ReLU)
     - Name
     - Mathematical Definition
     - Shape/Plot description & ASCII
   - Ensure rigorous/exam style tone.
   - Check constraints: Markdown, LaTeX, text-only plot, covers -10 to 10.

   Draft structure:
   ### Activation Function 1: Sigmoid (Logistic)
   **Mathematical Definition:**
   $$\sigma(x) = \frac{1}{1 + e^{-x}}, \quad x \in \mathbb{R}$$
   **Shape and Behavior (for $x \in [-10, 10]$):**
   The sigmoid function is smooth, strictly increasing, and S-shaped (logistic). It asymptotically approaches $0$ as $x \to -\infty$ and approaches $1$ as $x \to \infty$. The inflection point is at $(0, 0.5)$, where the function is most sensitive to changes in $x$. Between $-10$ and $10$, the curve is effectively bounded between $0$ and $1$.
   *(ASCII representation)*
   [Plot description/ASCII]

   ### Activation Function 2: Rectified Linear Unit (ReLU)
   **Mathematical Definition:**
   $$f(x) = \text{ReLU}(x) = \max(0, x) = \begin{cases} 0 & \text{if } x < 0 \\ x & \text{if } x \geq 0 \end{cases}$$
   **Shape and Behavior (for $x \in [-10, 10]$):**
   ReLU is a piecewise linear, non-differentiable (at $x=0$) function. For $x < 0$, the output is identically $0$. For $x \geq 0$, the function increases linearly with a slope of $1$. It introduces sparsity and mitigates the vanishing gradient problem compared to saturating functions.
   *(ASCII representation)*
   [Plot description/ASCII]

7.  **Refine & Check Constraints:**
   - "Name two well-known non-linear activation functions." -> Done.
   - "Give their mathematical definition with respect to the input $x \in \mathbb{R}$" -> Done.
   - "plot their rough shape between -10 and 10" -> I will provide a clear ASCII plot scaled to roughly match the -10 to 10 range, or a table/ASCII grid. Let's make a simple ASCII grid that spans -10 to 10.
   - Actually, a simple ASCII line plot is fine. I'll make sure it's labeled.
   - "Only this file is graded." -> I will output exactly the markdown content.
   - Tone: Exam style, rigorous.

   Let's construct the ASCII plots carefully.
   For Sigmoid: x from -10 to 10. y from 0 to 1.
   I'll do a simplified vertical representation or just describe it clearly with a few key points and a rough ASCII sketch.
   Actually, the prompt says "describe the shape in words, or give a table of values or ASCII art." So I'll provide both words and ASCII art for completeness.

   Sigmoid ASCII:
   y=1.0 |                       **********
         |                  ******
         |               ***
         |            **
   y=0.5 |----------*------------------- (0, 0.5)
         |         *
         |        *
         |      **
         |   ***
         | ******
   y=0.0 |**************************
         +----+----+----+----+----+----+----+----+----+----+--> x
        -10   -8   -6   -4   -2    0    2    4    6    8   10

   ReLU ASCII:
   y=10  |
         |               /
   y=5   |             /
         |           /
   y=0   |----------*--------------------- (0,0)
         |
   y=-5  |
         +----+----+----+----+----+----+----+----+----+----+--> x
        -10   -8   -6   -4   -2    0    2    4    6    8   10
   (Note: ReLU output is 0 for x<0, so it's flat on x-axis)

   Let's adjust ReLU ASCII to be more accurate:
   y=10  |                           /
         |                         /
   y=5   |                      /
         |                   /
   y=0   |----------------*/------------------ (0,0) flat line for x<0
         |
         +----+----+----+----+----+----+----+----+----+----+--> x
        -10   -8   -6   -4   -2    0    2    4    6    8   10

   I'll make it cleaner in markdown.

   Check mathematical rigor: Define piecewise, mention asymptotes, derivatives where relevant to shape. All good.
   Format: Markdown.
   I will write it out carefully.

   Structure:
   ### Question B Answer

   **1. Sigmoid (Logistic) Function**
   - Mathematical definition...
   - Shape & Plot...
   **2. Rectified Linear Unit (ReLU)**
   - Mathematical definition...
   - Shape & Plot...

   Add exam-style reasoning: mention why they are non-linear, how they behave, etc. Keep it concise.

   Let's draft it. 
   Self-Correction/Refinement during thought: 
   The prompt asks for "rigorous reasoning for each claim, as in a written exam." So I should explicitly state the domain, range, continuity, differentiability, and monotonicity to justify the shape claims.
   I'll ensure the LaTeX is correct.
   I'll make sure the ASCII plots are properly aligned in markdown code blocks or just raw text with consistent spacing.

   Draft:
   ### Activation Function 1: Sigmoid (Logistic)
   **Mathematical Definition:**
   $$\sigma(x) = \frac{1}{1 + e^{-x}}, \quad x \in \mathbb{R}$$

   **Analysis of Shape and Behavior ($x \in [-10, 10]$):**
   The sigmoid function is smooth, strictly monotonic increasing, and continuous over $\mathbb{R}$. As $x \to -\infty$, $e^{-x} \to \infty$, so $\sigma(x) \to 0$. As $x \to \infty$, $e^{-x} \to 0$, so $\sigma(x) \to 1$. Thus, the horizontal asymptotes are $y=0$ and $y=1$. The function is symmetric about the inflection point $(0, 0.5)$. Between $-10$ and $10$, the output is effectively bounded within $[0, 1]$.

   **Rough Plot:**
   ```
   y
   1.0 |                       **********
       |                  ******
       |               ***
   0.5 |----------*-------------------  (inflection at x=0)
       |         *
       |        *
       |      **
       |   ***
       | ******
   0.0 |**************************
       +----+----+----+----+----+----+----+----+----+----+--> x
      -10   -8   -6   -4   -2    0    2    4    6    8   10
   ```

   ### Activation Function 2: Rectified Linear Unit (ReLU)
   **Mathematical Definition:**
   $$f(x) = \text{ReLU}(x) = \max(0, x) = \begin{cases} 0 & \text{if } x < 0 \\ x & \text{if } x \geq 0 \end{cases}$$

   **Analysis of Shape and Behavior ($x \in [-10, 10]$):**
   ReLU is a piecewise linear, continuous function. For $x < 0$, the derivative is exactly $0$, resulting in a flat output. For $x > 0$, the derivative is exactly $1$, resulting in a linearly increasing output with slope $1$. At $x=0$, the function is non-differentiable (a "kink"), though a subgradient $\in [0,1]$ is used in practice. The range over the interval $[-10, 10]$ is $[0, 10]$.

   **Rough Plot:**
   ```
   y
   10  |                           /
       |                         /
    5  |                      /
       |                   /
    0  |----------------*/------------------  (kink at x=0)
       |
       +----+----+----+----+----+----+----+----+----+----+--> x
      -10   -8   -6   -4   -2    0    2    4    6    8   10
   ```

   This matches all constraints. It's rigorous, uses LaTeX, provides definitions, analyzes shape mathematically, and includes ASCII plots for -10 to 10. Ready. I will output exactly this content. No extra text. Format matches request.
   One minor thing: The prompt says "plot their rough shape between -10 and 10". I'll make sure the axes labels are clear. The ASCII art is fine.
   I will produce the final answer now. 
   Self-Correction/Verification during drafting:
   - Check math: Sigmoid definition correct. ReLU definition correct.
   - Check dimensions/claims: All rigorous.
   - Format: Markdown.
   - File: `/app/answers/B.md` (I just output the content as instructed: "Write your complete answer to `/app/answers/B.md` in Markdown... Only this file is graded." I will output just the markdown content.)
   - All good.✅
   Output matches response. 
   Proceeds. 
   [Output Generation] -> *Proceeds*
   *(Note: I will ensure the markdown formatting is exact and contains no conversational filler, as per system prompt "Reply only with the exact content of the answer file that the instructions ask for")*
   Done. 
   Output Generation. 
   [Final Check of the Prompt]: "Write your complete answer to `/app/answers/B.md` in Markdown... Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output exactly the markdown text. No extra words. All constraints met.✅
   Output matches the drafted text. 
   Proceeds. 
   [Output] -> *See response.* 
   *(Self-Correction/Refinement during thought)*: I should make sure the ASCII plots are properly aligned and readable in monospace. I'll use a code block for the ASCII art to preserve spacing. The prompt allows ASCII art. I'll keep it clean.
   All good. 
   Output Generation. 
   [Done.] 
   *Output Generation* (matches the final refined draft)
   *(Note: I will strip any introductory/concluding remarks to strictly follow "Reply only with the exact content of the answer file")*
   Proceeds. 
   [Output Generation] -> *Proceeds*
