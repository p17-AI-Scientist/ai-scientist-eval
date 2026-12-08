The user wants me to solve Question C of the exam.

**Problem Context:**
- $U_1, U_2, U_3$ are i.i.d. Uniform $([0, 1])$ random variables.
- $L = \min(U_1, U_2, U_3)$
- $M = \max(U_1, U_2, U_3)$

**Question C:**
Calculate the conditional probability density of $L$ given $M$.

**Steps:**
1.  **Formula:** The conditional PDF $f_{L|M}(x|y)$ is defined as $f_{L|M}(x|y) = \frac{f_{L,M}(x,y)}{f_M(y)}$, where $f_{L,M}(x,y)$ is the joint PDF of $L$ and $M$, and $f_M(y)$ is the marginal PDF of $M$.

2.  **Recall results from previous parts (or derive if needed):**
    *   From Question A: $f_M(y) = 3y^2$ for $y \in [0, 1]$.
    *   From Question B: $f_{L,M}(x,y) = 6(y-x)$ for $0 \le x < y \le 1$, and 0 otherwise.

3.  **Calculation:**
    *   For a fixed $y \in (0, 1]$, the support of $L|M=y$ is $x \in [0, y)$.
    *   $f_{L|M}(x|y) = \frac{6(y-x)}{3y^2} = \frac{2(y-x)}{y^2}$.

4.  **Formatting:**
    *   Markdown format.
    *   Rigorous reasoning.
    *   LaTeX for math.

**Structure of the Answer:**
1.  Definition of conditional density.
2.  Statement of the marginal density $f_M(y)$ (from part A).
3.  Statement of the joint density $f_{L,M}(x,y)$ (from part B).
4.  Division to get the conditional density.
5.  Simplification and defining the domain.

**Let's write out the content:**

To find the conditional probability density $f_{L|M}(x|y)$, we use the formula:
$$ f_{L|M}(x|y) = \frac{f_{L,M}(x,y)}{f_M(y)} $$

From Question A, the marginal density of $M$ is:
$$ f_M(y) = 3y^2 \quad \text{for } y \in [0, 1] $$

From Question B, the joint density of $L$ and $M$ is:
$$ f_{L,M}(x,y) = 6(y-x) \quad \text{for } 0 \le x < y \le 1 $$

Thus, for a fixed $y \in (0, 1]$ and $x \in [0, y)$:
$$ f_{L|M}(x|y) = \frac{6(y-x)}{3y^2} = \frac{2(y-x)}{y^2} $$

We can simplify this expression:
$$ f_{L|M}(x|y) = \frac{2}{y} - \frac{2x}{y^2} $$

The support is $0 \le x < y$.

Check normalization for fixed $y$:
$$ \int_0^y \frac{2(y-x)}{y^2} \, dx = \frac{1}{y^2} \left[ 2yx - x^2 \right]_0^y = \frac{1}{y^2} (2y^2 - y^2) = \frac{y^2}{y^2} = 1. $$

So the derivation is correct.

**Final Polish:**
Write it clearly as requested.

**Drafting the text in German:**

Um die bedingte Wahrscheinlichkeitsdichte $f_{L|M}(x|y)$ von $L$ gegeben $M=y$ zu berechnen, verwenden wir die Definition:
$$ f_{L|M}(x|y) = \frac{f_{L,M}(x,y)}{f_M(y)} $$

Wir setzen die Ergebnisse aus den vorherigen Fragen ein:
1. Die Randdichte von $M$ (aus Frage A) ist $f_M(y) = 3y^2$ für $y \in [0, 1]$.
2. Die gemeinsame Dichte von $L$ und $M$ (aus Frage B) ist $f_{L,M}(x,y) = 6(y-x)$ für $0 \le x < y \le 1$.

Für $y \in (0, 1]$ und $x \in [0, y)$ ergibt sich:
$$ f_{L|M}(x|y) = \frac{6(y-x)}{3y^2} = \frac{2(y-x)}{y^2} $$

Daraus folgt für die bedingte Dichte:
$$ f_{L|M}(x|y) = \begin{cases} \frac{2(y-x)}{y^2} & \text{für } 0 \le x < y, \\ 0 & \text{sonst}. \end{cases} $$

Optional: Man kann den Ausdruck auch als lineare Funktion in $x$ schreiben: $\frac{2}{y} - \frac{2x}{y^2}$. Das ist äquivalent.

The question asks for "die bedingte Wahrscheinlichkeitsdichte", so providing the function definition with its domain is the standard complete answer.

I will formulate the response now.

**Double Check:**
- Are $U_i$ i.i.d? Yes.
- Is $L$ min, $M$ max? Yes.
- $f_M(y) = 3y^2$. Correct.
- $f_{L,M}(x,y) = 6(y-x)$. Correct.
- Division: $6/3 = 2$. Correct.
- Domain: $0 \le x < y$. Correct.

Ready to generate.
