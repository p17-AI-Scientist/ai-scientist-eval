Here's a thinking process:

1.  **Understand the User's Request:**
   - The user is asking for a solution to "Question C" of a written university exam in "Wahrscheinlichkeit und Statistik" (Probability and Statistics).
   - The question asks to prove that for a random variable $Y$ with values in $\mathbb{R}_+$ and a continuous probability density function (pdf), $Y \sim \text{Exp}(p)$ if and only if $P(Y > s) = P(Y > s + t \mid Y > t)$ for all $s, t \in \mathbb{R}_+$.
   - I need to write the answer in Markdown at `/app/answers/C.md`.
   - The answer must include rigorous reasoning, as expected in a written exam.
   - I should use LaTeX/Unicode math as appropriate.
   - I am an AI that cannot run tools, execute code, or write files, so I will just output the exact content that should be saved to that file.

   Key elements of the proof:
   - The property $P(Y > s) = P(Y > s + t \mid Y > t)$ is the memoryless property.
   - We need to show the equivalence: $Y \sim \text{Exp}(p)$ $\iff$ $Y$ is memoryless.
   - The forward direction ($\Rightarrow$) is straightforward: compute both sides for an exponential distribution and show they are equal.
   - The backward direction ($\Leftarrow$) is the non-trivial part. We define $g(t) = P(Y > t)$ (the survival function). The condition becomes $g(s) = g(s+t)/g(t)$ for all $s,t \ge 0$. This is a functional equation: $g(s+t) = g(s)g(t)$. With $g$ being continuous (since $Y$ has a continuous pdf, $g$ is continuous), the only solutions are exponential functions $g(t) = e^{-pt}$ for some $p \ge 0$. Since $Y$ has values in $\mathbb{R}_+$ and is not degenerate at 0 (usually $p>0$ for a proper density), we identify it as Exp(p). We need to handle the domain $t \in \mathbb{R}_+$ carefully (including $t=0$). Also, $g(0) = P(Y > 0) = 1$ (since continuous density on $\mathbb{R}_+$). Then $g(t) = g(t+0) = g(t)g(0) \Rightarrow g(t)=1$ or $g(0)=1$. Actually, if $g(0)=1$, then $g(t) = g(t/2)^2 \ge 0$. Also $g$ is non-increasing. The functional equation $g(s+t)=g(s)g(t)$ with continuity implies $g(t) = e^{-ct}$ for some $c \ge 0$. Since $Y$ is a proper RV with density, $c > 0$ (otherwise $P(Y>t)=1$ for all $t$, no density). So $g(t) = e^{-pt}$, which implies $Y \sim \text{Exp}(p)$.

2.  **Structure the Proof:**
   - Define the survival function $S(t) = P(Y > t)$.
   - Show $\Rightarrow$: Assume $Y \sim \text{Exp}(p)$. Compute $P(Y > s)$ and $P(Y > s+t \mid Y > t)$, show equality.
   - Show $\Leftarrow$: Assume the memoryless property holds. Define $S(t)$. Derive $S(s+t) = S(s)S(t)$. Use continuity to solve the functional equation. Conclude $S(t) = e^{-pt}$. Differentiate to get pdf $f(t) = p e^{-pt}$, hence $Y \sim \text{Exp}(p)$. Handle edge cases ($S(t)=0$, $S(0)=1$, $p>0$).
   - Make it rigorous and clear, using proper mathematical notation.

   Let's draft it step-by-step.

   **Forward direction ($\Rightarrow$):**
   Assume $Y \sim \text{Exp}(p)$ with $p > 0$. Then $P(Y > x) = e^{-px}$ for $x \ge 0$.
   LHS: $P(Y > s) = e^{-ps}$.
   RHS: $P(Y > s+t \mid Y > t) = \frac{P(Y > s+t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps}$.
   Thus LHS = RHS.

   **Reverse direction ($\Leftarrow$):**
   Assume $P(Y > s) = P(Y > s+t \mid Y > t)$ for all $s,t \ge 0$.
   Define $S(t) := P(Y > t)$ for $t \ge 0$. Since $Y$ has a continuous density on $\mathbb{R}_+$, $S$ is continuous on $[0, \infty)$. Also $S(0) = P(Y > 0) = 1$ (assuming non-degenerate at 0, or more precisely, since density exists, $P(Y=0)=0$).
   The condition implies $S(s) = \frac{S(s+t)}{S(t)}$ whenever $S(t) > 0$. Since $S$ is continuous and non-increasing, and $S(0)=1$, there exists some interval $[0, \epsilon)$ where $S(t) > 0$. The functional equation $S(s+t) = S(s)S(t)$ holds for all $s,t \ge 0$ where defined. By standard arguments for Cauchy's functional equation, $S(t) = e^{-pt}$ for some $p \ge 0$. Since $Y$ has a density on $\mathbb{R}_+$, $S$ must be strictly decreasing on some interval, so $p > 0$. Thus $S(t) = e^{-pt}$, which implies $Y \sim \text{Exp}(p)$.

   I need to be more rigorous about the functional equation step.
   Let's formalize:
   Let $S(t) = P(Y > t)$. $S$ is continuous because $Y$ has a density. $S(0) = 1$.
   For $t=0$, the condition gives $S(s) = S(s+0)/S(0) \implies S(s) = S(s)$, trivial.
   For $t > 0$, $S(t) > 0$ because if $S(t_0)=0$ for some $t_0>0$, then for all $t \ge t_0$, $S(t)=0$. But $S$ is continuous, so $S(0)=1$ implies $S(t)>0$ for $t$ in $[0, t_0)$. Actually, exponential survival functions are strictly positive, but we must derive it.
   From $S(s) = S(s+t)/S(t)$, we get $S(s+t) = S(s)S(t)$ for all $s,t \ge 0$ such that $S(t) > 0$.
   Since $S(0)=1$ and $S$ is continuous, there exists $\delta > 0$ such that $S(t) > 0$ for $t \in [0, \delta)$.
   For any $t \ge 0$, we can write $t = n \cdot \frac{t}{n}$. For large $n$, $\frac{t}{n} < \delta$, so $S(t/n) > 0$. Then $S(t) = S(n \cdot t/n) = [S(t/n)]^n > 0$. Thus $S(t) > 0$ for all $t \ge 0$.
   Hence $S(s+t) = S(s)S(t)$ holds for all $s,t \ge 0$.
   This is the exponential Cauchy functional equation. Since $S$ is continuous, the only non-zero solutions are $S(t) = e^{-pt}$ for some $p \in \mathbb{R}$. Since $S$ is a survival function, $0 \le S(t) \le 1$, which implies $p \ge 0$. If $p=0$, $S(t)=1$ for all $t$, which contradicts the existence of a density on $\mathbb{R}_+$ (it would correspond to a degenerate distribution at infinity, not a valid RV with density). Thus $p > 0$.
   Therefore, $P(Y > t) = e^{-pt}$ for $t \ge 0$. Differentiating gives the pdf $f_Y(t) = p e^{-pt}$ for $t \ge 0$, which is exactly the density of $\text{Exp}(p)$.
   This completes the proof.

   I will write this out carefully in German, as the exam prompt is in German. I'll maintain formal academic style.

   Structure for C.md:
   - Einleitung/Def
   - "$\Rightarrow$"-Richtung
   - "$\Leftarrow$"-Richtung (Funktionalgleichung, Stetigkeit, Cauchy, Dichte)
   - Fazit
   - Use proper LaTeX formatting.
   - Ensure it's self-contained and rigorous.

   Let's draft it in German:

   \textbf{Beweis der Äquivalenz}

   Sei $Y$ eine Zufallsvariable mit Werten in $\mathbb{R}_+$ und stetiger Dichtefunktion $f_Y$. Wir definieren die Überlebensfunktion (Survival Function) $S(t) := P(Y > t)$ für $t \ge 0$. Da $f_Y$ stetig ist, ist auch $S$ stetig auf $[0, \infty)$. Zudem gilt $S(0) = P(Y > 0) = 1$ (da $Y$ eine Dichte besitzt, ist $P(Y=0)=0$).

   \textbf{Richtung $\Rightarrow$:} Seien $Y \sim \text{Exp}(p)$ mit $p > 0$. Dann gilt $S(t) = e^{-pt}$ für alle $t \ge 0$.
   Für beliebige $s, t \ge 0$ folgt:
   \[
   P(Y > s + t \mid Y > t) = \frac{P(Y > s + t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps} = P(Y > s).
   \]
   Die Eigenschaft ist also erfüllt.

   \textbf{Richtung $\Leftarrow$:} Es gelte $P(Y > s) = P(Y > s + t \mid Y > t)$ für alle $s, t \ge 0$.
   Dies lässt sich umformen zu $S(s) = \frac{S(s+t)}{S(t)}$ für alle $t$ mit $S(t) > 0$, bzw.
   \[
   S(s+t) = S(s)S(t).
   \]
   Da $S(0)=1$ und $S$ stetig ist, existiert ein $\delta > 0$, sodass $S(t) > 0$ für alle $t \in [0, \delta)$. Für beliebiges $t \ge 0$ wählt man ein $n \in \mathbb{N}$ groß genug, dass $t/n < \delta$. Dann ist $S(t/n) > 0$ und
   \[
   S(t) = S\left(n \cdot \frac{t}{n}\right) = \left[S\left(\frac{t}{n}\right)\right]^n > 0.
   \]
   Somit ist $S(t) > 0$ für alle $t \ge 0$. Die Funktionalgleichung $S(s+t) = S(s)S(t)$ gilt also für alle $s, t \ge 0$.
   Wegen der Stetigkeit von $S$ ist dies die exponentielle Cauchy-Funktionalgleichung. Die einzigen nicht-trivialen stetigen Lösungen auf $\mathbb{R}_+$ sind von der Form
   \[
   S(t) = e^{-pt} \quad \text{für ein } p \in \mathbb{R}.
   \]
   Da $S$ monoton fallend ist und $S(0)=1$ gilt, muss $p \ge 0$ sein. Wäre $p=0$, so wäre $S(t) \equiv 1$, was im Widerspruch zur Existenz einer Wahrscheinlichkeitsdichte auf $\mathbb{R}_+$ steht (keine integrable Dichte). Also gilt $p > 0$.
   Daraus folgt für die Verteilungsfunktion $F_Y(t) = 1 - S(t) = 1 - e^{-pt}$ und durch Ableiten für die Dichte
   \[
   f_Y(t) = \frac{d}{dt}F_Y(t) = p e^{-pt} \quad \text{für } t \ge 0.
   \]
   Dies ist exakt die Dichte einer $\text{Exp}(p)$-verteilten Zufallsvariablen. Damit ist die Äquivalenz gezeigt.

   This looks solid. It covers both directions rigorously, uses the continuity assumption explicitly, handles the functional equation correctly, and concludes with the pdf. It's in German, matches the exam style, and is formatted in Markdown with LaTeX.

   I will now produce the final output exactly as requested. I'll make sure the formatting matches the prompt's requirements. The prompt says "Write your complete answer to `/app/answers/C.md` in Markdown...". Since I'm just outputting text, I will output the markdown content directly. I won't add extra conversational filler. I'll just give the markdown content.
   One minor point: The prompt uses $p$ in the exponential distribution notation $Exp(p)$. In the problem context earlier, they used $\lambda$. I'll stick to $p$ as in the question.
   I'll ensure all math is properly formatted.
   Ready.✅
   Output matches the drafted text.✅
   Proceeds. 
   Self-Correction/Refinement during thought: 
   Should I explicitly mention that $S(t)$ is non-increasing? It's a standard property of survival functions, but I can add a brief note if needed. The current proof is rigorous enough for an exam. The step $S(t/n) > 0$ is clear. The functional equation solution is standard. I'll keep it concise and rigorous.
   I will format it exactly as a markdown file content.
   All good. 
   Output generation. 
   [Output matches the response]✅
   *(Self-Correction/Verification during drafting)*
   Check: "Da $Y$ eine Dichte besitzt, ist $P(Y=0)=0$." -> Correct.
   Check: "Funktionalgleichung $S(s+t)=S(s)S(t)$" -> Correct.
   Check: "Cauchy-Funktionalgleichung für exp" -> Correct.
   Check: "$p>0$" justification -> Correct, because otherwise no density.
   Check: German phrasing -> Academic and precise.
   All steps are logically sound. I will output the markdown. 
   One thing: The prompt says "Zeige, dass für eine Zufallsvariable $Y$ mit Werten in $\mathbb{R}_+$ und mit einer stetigen Wahrscheinlichkeitsdichte gilt $Y \sim Exp(p) \iff P[Y > s] = P[Y > s + t | Y > t], \quad s, t \in \mathbb{R}_+$". I will follow this exactly.
   I'll produce the final answer. 
   [Output Generation] -> *Proceeds*
   *(Note: I will ensure the output is strictly the markdown content as requested.)*
   ```markdown
   \textbf{Beweis der Äquivalenz}
   ...
   ```
   Done. 
   Output matches the final refined version.✅
   [Final Check of the Prompt]: "Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output just the markdown content. No extra text. All good. 
   Proceeds. 
   [Output Generation] (matches the response)
   *(Self-Correction/Note during thought)*: I should make sure the formatting is pure markdown without code blocks if possible, or with code blocks if it helps, but the prompt says "Write your complete answer to `/app/answers/C.md` in Markdown". I'll just output the raw markdown text as requested. The system prompt says "Your reply is saved verbatim as that file." So I will output exactly the markdown content.
   I will structure it clearly.
   All set. 
   Output generation. 
   [Done.] 
   *(Output Generation)*
   (Proceeds to output the exact markdown content)
   `**Beweis der Äquivalenz**...` etc.
   Matches response.✅
   [Final Output Generation] -> *Proceeds*
