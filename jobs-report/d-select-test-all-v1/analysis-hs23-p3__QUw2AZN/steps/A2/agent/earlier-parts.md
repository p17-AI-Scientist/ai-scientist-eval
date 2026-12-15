# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 3 (8 points)

## Problem context

Sei $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ die Funktion $f(x, y) = \sin(x) \cos(y)$.

## Question A1 (1 point)

Begründen Sie, warum $f$ eine $C^\infty$-Funktion ist.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Lösung A1: Begründung, dass $f$ eine $C^\infty$-Funktion ist

Gegeben ist $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ mit $f(x, y) = \sin(x)\cos(y)$.

**Behauptung:** $f \in C^\infty\bigl((-3, 3) \times (-3, 3)\bigr)$, d. h., $f$ ist unendlich oft differenzierbar auf seinem Definitionsbereich.

---

*Begründung:*

1. **Die Funktionen $\sin$ und $\cos$ sind $C^\infty$ auf $\mathbb{R}$.**

   Es gilt für alle $n \in \mathbb{N}_0$:
   - $\dfrac{d^n}{dx^n}\,\sin(x) = \sin\!\bigl(x + \tfrac{n\pi}{2}\bigr)$,
   - $\dfrac{d^n}{dy^n}\,\cos(y) = \cos\!\bigl(y + \tfrac{n\pi}{2}\bigr)$.

   Da $\sin$ und $\cos$ auf ganz $\mathbb{R}$ stetig sind, sind beide Funktionen auf jedem Intervall (also insbesondere auf $(-3,3)$) $C^\infty$-Funktionen.

2. **Produktregel für $C^\infty$-Funktionen.**

   Seien $g, h$ zwei Funktionen, die auf offenen Mengen $U, V \subseteq \mathbb{R}$ $C^\infty$ sind. Dann ist die Funktion
   $$F: U \times V \to \mathbb{R}, \quad F(x, y) = g(x)\,h(y)$$
   eine $C^\infty$-Funktion auf $U \times V$.

   *Begründung:* Für beliebiges $k \in \mathbb{N}_0$ und beliebige partielle Ableitungen der Ordnung $k$ der Form
   $$\frac{\partial^{k} F}{\partial x^{a}\,\partial y^{b}} \quad\text{mit } a + b = k$$
   gilt nach der Produktregel (Leibniz-Regel für partielle Ableitungen)
   $$\frac{\partial^{k} F}{\partial x^{a}\,\partial y^{b}}(x, y) = g^{(a)}(x)\;h^{(b)}(y).$$
   Da $g \in C^\infty(U)$ und $h \in C^\infty(V)$, sind $g^{(a)}$ und $h^{(b)}$ auf ihren Definitionsbereichen stetig. Somit ist auch jede gemischte partielle Ableitung von $F$ stetig. Da $k$ beliebig gewählt werden kann, ist $F \in C^\infty(U \times V)$.

3. **Anwendung auf das gegebene Beispiel.**

   Setze $g(x) = \sin(x)$ und $h(y) = \cos(y)$. Beide Funktionen sind auf $(-3, 3)$ $C^\infty$. Damit ist
   $$f(x, y) = g(x)\,h(y) = \sin(x)\cos(y)$$
   eine $C^\infty$-Funktion auf $(-3, 3) \times (-3, 3)$.

   Konkret gilt für alle partiellen Ableitungen der Ordnung $k = a + b$:
   $$\frac{\partial^{a+b} f}{\partial x^{a}\,\partial y^{b}}(x, y) = \sin^{(a)}(x)\;\cos^{(b)}(y),$$
   und jede solche Ableitung ist auf $(-3, 3) \times (-3, 3)$ stetig.

---

**Fazit:** Die Funktion $f(x, y) = \sin(x)\cos(y)$ ist auf $(-3, 3) \times (-3, 3)$ unendlich oft differenzierbar, d. h., $f \in C^\infty$.
$\quad\blacksquare$
