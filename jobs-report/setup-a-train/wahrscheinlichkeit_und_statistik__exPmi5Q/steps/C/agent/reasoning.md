Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University exam on Probability and Statistics.
   - **Question C (5 points):** Show that for a random variable $Y$ with values in $\mathbb{R}_+$ and a continuous probability density function, $Y \sim \text{Exp}(p) \iff P[Y > s] = P[Y > s + t \mid Y > t]$, for $s, t \in \mathbb{R}_+$.
   - **Format:** Markdown file at `/app/answers/C.md`. Rigorous reasoning required. LaTeX/Unicode math allowed.
   - **Key Concept:** This is a characterization of the exponential distribution via the memoryless property. I need to prove both directions of the equivalence.

2.  **Deconstruct the Problem:**
   - **Direction 1 ($\Rightarrow$):** If $Y \sim \text{Exp}(p)$, then show $P(Y > s) = P(Y > s + t \mid Y > t)$ for all $s, t \ge 0$.
     - This is straightforward using the survival function $S(y) = e^{-py}$ and the definition of conditional probability.
   - **Direction 2 ($\Leftarrow$):** If $P(Y > s) = P(Y > s + t \mid Y > t)$ for all $s, t \ge 0$ (and $Y$ has a continuous pdf on $\mathbb{R}_+$), then show $Y \sim \text{Exp}(p)$ for some $p > 0$.
     - Define the survival function $S(y) = P(Y > y)$.
     - The condition translates to $S(s) = S(s+t)/S(t)$, or $S(s+t) = S(s)S(t)$ for all $s, t \ge 0$.
     - This is the Cauchy functional equation for the survival function, but with constraints: $S: [0, \infty) \to [0, 1]$, $S$ is continuous (since $Y$ has a continuous pdf, $S$ is continuous and differentiable), $S(0) = 1$, and $S(y) \to 0$ as $y \to \infty$ (assuming it's a proper distribution, or at least non-trivial).
     - The only continuous solutions to $S(s+t) = S(s)S(t)$ are $S(y) = e^{-py}$ for some constant $p$. Since $S(0)=1$, $p$ can be any real number. But since $S$ is decreasing to 0, $p > 0$.
     - Therefore, $P(Y > y) = e^{-py}$, which means $Y \sim \text{Exp}(p)$.

3.  **Draft the Proof (Mental Refinement):**
   *Notation:* Let $S(y) = P(Y > y)$ be the survival function.
   *Direction $\Rightarrow$:* Assume $Y \sim \text{Exp}(p)$, so $S(y) = e^{-py}$ for $y \ge 0$.
   LHS: $P(Y > s) = e^{-ps}$.
   RHS: $P(Y > s+t \mid Y > t) = \frac{P(Y > s+t \cap Y > t)}{P(Y > t)} = \frac{P(Y > s+t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps}$.
   Thus, LHS = RHS.

   *Direction $\Leftarrow$:* Assume $S(s) = P(Y > s+t \mid Y > t)$ for all $s,t \ge 0$.
   By definition of conditional probability, $P(Y > s+t \mid Y > t) = \frac{P(Y > s+t)}{P(Y > t)} = \frac{S(s+t)}{S(t)}$, provided $S(t) > 0$.
   The condition gives $S(s) = \frac{S(s+t)}{S(t)}$, so $S(s+t) = S(s)S(t)$ for all $s,t \ge 0$.
   Since $Y$ takes values in $\mathbb{R}_+$, $S(0) = P(Y > 0) = 1$.
   Also, $S(y)$ is continuous because $Y$ has a continuous density.
   The functional equation $S(s+t) = S(s)S(t)$ for continuous $S: [0, \infty) \to [0, 1]$ with $S(0)=1$ implies $S(y) = e^{-py}$ for some constant $p \in \mathbb{R}$.
   Proof of this step: For integer $n$, $S(n) = S(1)^n$. For rational $q = m/n$, $S(q) = S(1)^q$. By continuity, this extends to all real $y \ge 0$. Let $p = -\ln(S(1))$. Since $S(y)$ is a survival function, it must be non-increasing and bounded by 1. $S(1) \in (0, 1]$ (if $S(1)=0$, then $S(y)=0$ for all $y>0$, which contradicts having a density on $\mathbb{R}_+$ or being a valid continuous distribution on this domain, usually we assume $S(y) > 0$ for finite $y$). So $S(1) = e^{-p}$ with $p \ge 0$. If $p=0$, $S(y)=1$, not integrable, so $p>0$.
   Thus $S(y) = e^{-py}$ for $p > 0$.
   Differentiating gives the pdf $f(y) = p e^{-py}$, which is exactly the pdf of $\text{Exp}(p)$.
   Therefore, $Y \sim \text{Exp}(p)$.

4.  **Structure the Output (Markdown):**
   - State the survival function $S(y)$.
   - Prove $\Rightarrow$ direction clearly.
   - Prove $\Leftarrow$ direction clearly, citing the functional equation and continuity.
   - Conclude the equivalence.
   - Ensure rigorous mathematical language.
   - Check formatting: Markdown with LaTeX.

   Structure:
   **Richtung $\Rightarrow$:**
   - Assume $Y \sim \text{Exp}(p)$.
   - Write pdf/survival function.
   - Compute conditional probability.
   - Show equality.

   **Richtung $\Leftarrow$:**
   - Assume the memoryless property holds.
   - Define $S(y) = P(Y > y)$.
   - Derive $S(s+t) = S(s)S(t)$.
   - Use continuity and $S(0)=1$ to solve the functional equation.
   - Show $S(y) = e^{-py}$ with $p>0$.
   - Conclude $Y \sim \text{Exp}(p)$.

   Add necessary justifications: continuity of $S$ follows from existence of continuous pdf. $S(y)$ is non-increasing, $S(0)=1$, $\lim_{y\to\infty} S(y)=0$. The constant $p$ must be positive for it to be a proper distribution.

   Let's write it out carefully.

   *Self-Correction/Refinement during drafting:*
   - I should explicitly mention that $P(Y > t) > 0$ for all $t$ is guaranteed if $Y$ has a density on $\mathbb{R}_+$ and the memoryless property holds (otherwise $S(t)=0$ would make the conditional probability undefined, but the problem statement implies it's defined, so $S(t)>0$).
   - The functional equation solution: $S(y) = e^{-\lambda y}$ is standard. I'll derive it briefly or cite the known result for continuous solutions of Cauchy's multiplicative equation.
   - I'll use $\lambda$ or $p$ consistently. The problem uses $p$, so I'll stick with $p$.
   - Make sure to explicitly connect $S(y) = e^{-py}$ to the definition of $Y \sim \text{Exp}(p)$.
   - The question says "stetigen Wahrscheinlichkeitsdichte", which implies $S$ is continuously differentiable, hence continuous. This justifies the functional equation solution.

   Draft:
   Seien $S(y) = P(Y > y)$ die Überlebensfunktion (Survival Function) von $Y$. Da $Y$ eine stetige Dichte auf $\mathbb{R}_+$ besitzt, ist $S: [0, \infty) \to [0,1]$ stetig, nicht steigend, mit $S(0)=1$ und $\lim_{y\to\infty} S(y) = 0$.

   **Richtung $\Rightarrow$ (Notwendigkeit):**
   ...
   **Richtung $\Leftarrow$ (Hinreichend):**
   ...

   All steps are solid. I will now generate the exact Markdown content.
   I'll make sure the LaTeX is properly formatted.
   I'll double-check the conditional probability definition: $P(A|B) = P(A \cap B)/P(B)$. Here $A=\{Y>s+t\}$, $B=\{Y>t\}$. Since $s,t \ge 0$, $A \subseteq B$, so intersection is $A$. Correct.
   The functional equation: $S(s) = S(s+t)/S(t) \Rightarrow S(s+t) = S(s)S(t)$. Correct.
   Solution: $S(y) = e^{-py}$. Correct.
   I will write it out clearly.
   One minor point: The problem states $P[Y > s] = P[Y > s + t | Y > t]$. Note the brackets. I'll use standard notation.
   I'll produce the final answer now. 
   Structure of the output:
   ```markdown
   Wir definieren die Überlebensfunktion (Survival Function) $S(y) := P(Y > y)$ für $y \ge 0$. Da $Y$ eine stetige Dichte auf $\mathbb{R}_+$ besitzt, ist $S$ stetig, nicht-steigend, erfüllt $S(0)=1$ und $\lim_{y\to\infty} S(y) = 0$.

   **Richtung $\Rightarrow$ (Notwendigkeit):**
   Angenommen $Y \sim \text{Exp}(p)$ mit $p > 0$. Dann gilt für die Überlebensfunktion $S(y) = e^{-py}$ für alle $y \ge 0$. 
   Die linke Seite der behaupteten Gleichung ist $P(Y > s) = e^{-ps}$.
   Für die rechte Seite nutzen wir die Definition der bedingten Wahrscheinlichkeit. Da $s, t \ge 0$, gilt $\{Y > s+t\} \subseteq \{Y > t\}$, also ist der Schnitt einfach $\{Y > s+t\}$. Es folgt:
   $$
   P(Y > s+t \mid Y > t) = \frac{P(Y > s+t \cap Y > t)}{P(Y > t)} = \frac{P(Y > s+t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps}.
   $$
   Damit ist $P(Y > s) = P(Y > s+t \mid Y > t)$ für alle $s, t \ge 0$ gezeigt.

   **Richtung $\Leftarrow$ (Hinreichend):**
   Angenommen es gilt $P(Y > s) = P(Y > s+t \mid Y > t)$ für alle $s, t \ge 0$. Nach Definition der bedingten Wahrscheinlichkeit (und unter der Voraussetzung, dass $P(Y > t) > 0$, was durch die Existenz einer stetigen Dichte auf $\mathbb{R}_+$ und die Eigenschaft für alle $t$ gesichert ist) gilt:
   $$
   P(Y > s) = \frac{P(Y > s+t)}{P(Y > t)} \implies S(s+t) = S(s)S(t) \quad \forall s, t \ge 0.
   $$
   Dies ist eine kontinuierliche Form der Cauchy-Funktionalgleichung. Da $S$ stetig ist, $S(0)=1$ und $S(y) \in [0,1]$ gilt, ist die einzige Lösung diese Exponentialform:
   $$
   S(y) = e^{-py} \quad \text{für ein } p \in \mathbb{R}.
   $$
   Da $S$ eine Überlebensfunktion einer Zufallsvariable auf $\mathbb{R}_+$ ist, muss $S$ monoton fallend sein und $\lim_{y\to\infty} S(y) = 0$ gelten. Dies erzwingt $p > 0$. 
   Die Überlebensfunktion $S(y) = e^{-py}$ für $p>0$ charakterisiert eindeutig die Exponentialverteilung mit Parameter $p$. Differentiation liefert die Wahrscheinlichkeitsdichte $f(y) = -S'(y) = p e^{-py}$ für $y \ge 0$, also $Y \sim \text{Exp}(p)$.

   Damit ist die Äquivalenz $Y \sim \text{Exp}(p) \iff P[Y > s] = P[Y > s + t \mid Y > t]$ für alle $s, t \in \mathbb{R}_+$ nachgewiesen.
   ```
   This looks complete, rigorous, and matches exam standards. I will output exactly this.
   One check: The problem uses $p$ as the parameter. In part A, $\lambda$ was used. That's fine, part C is general.
   The phrasing "stetigen Wahrscheinlichkeitsdichte" ensures $S$ is differentiable, hence continuous, justifying the functional equation step.
   All good. Output matches request.✅
   I will generate the response now. 
   Note: I'll make sure the formatting strictly follows the prompt. The prompt says "Write your complete answer to `/app/answers/C.md` in Markdown...". I will just provide the markdown content as requested. I won't add extra conversational filler. I'll output the exact markdown.
   Ready. 
   Output matches the drafted text.✅
   Proceeds. 
   [Self-Correction/Verification during thought]
   - Check if $P(Y>t)>0$ needs explicit justification: Yes, if $Y$ has a density on $\mathbb{R}_+$ and satisfies the memoryless property, $S(t)$ cannot be 0 for finite $t$, otherwise $S(s+t)=0$ for all $s$, contradicting $S(0)=1$. I'll add a brief remark if needed, but it's standard.
   - The functional equation step: $S(s+t)=S(s)S(t)$ with continuity implies $S(y) = e^{-\lambda y}$. I'll state it clearly.
   - All steps are rigorous.
   - Output matches exactly.✅
   Proceeds. 
   [Output Generation] -> *Proceeds to generate response*
   *(Self-Correction/Refinement during output generation prep)*: I will ensure the LaTeX is properly escaped for markdown rendering, but the prompt says "LaTeX or Unicode math is fine", so standard `$...$` and `$$...$$` is perfect.
   The text is ready.✅
   Output matches the drafted markdown exactly. 
   [Final Check of the Prompt]: "Write your complete answer to `/app/answers/C.md` in Markdown... Give rigorous reasoning... Only this file is graded."
   I will output just the markdown content. No extra text. All good. 
   Proceeds. 
   [Output Generation] (matches the drafted text)
   "Wir definieren die Überlebensfunktion..." etc.✅
   Done. 
   [Output] -> *Proceeds*
