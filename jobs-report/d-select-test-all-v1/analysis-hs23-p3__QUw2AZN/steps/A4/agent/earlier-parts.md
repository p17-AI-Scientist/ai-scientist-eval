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

## Earlier part 2

## Question A2 (2 points)

Berechnen Sie für alle $(x, y)$ im Definitionsbereich von $f$ den Gradienten und die Hessische von $f$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Lösung A2: Gradient und Hessische Matrix von $f$

Gegeben ist $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ mit
$$f(x, y) = \sin(x)\,\cos(y).$$

---

## 1. Gradient von $f$

Der Gradient von $f$ ist definiert als
$$\nabla f(x, y) = \begin{pmatrix} \dfrac{\partial f}{\partial x}(x, y) \\[1.2ex] \dfrac{\partial f}{\partial y}(x, y) \end{pmatrix}.$$

### Erste partielle Ableitungen

Wir berechnen die partiellen Ableitungen erster Ordnung:

$$\frac{\partial f}{\partial x}(x, y) = \frac{\partial}{\partial x}\bigl[\sin(x)\,\cos(y)\bigr] = \cos(x)\,\cos(y)$$

(da $\cos(y)$ bezüglich $x$ konstant ist), und

$$\frac{\partial f}{\partial y}(x, y) = \frac{\partial}{\partial y}\bigl[\sin(x)\,\cos(y)\bigr] = \sin(x)\,\bigl(-\sin(y)\bigr) = -\sin(x)\,\sin(y)$$

(da $\sin(x)$ bezüglich $y$ konstant ist).

### Ergebnis: Gradient

$$\nabla f(x, y) = \begin{pmatrix} \cos(x)\,\cos(y) \\[1ex] -\sin(x)\,\sin(y) \end{pmatrix}.$$

---

## 2. Hessische Matrix von $f$

Die Hessische Matrix ist definiert als
$$H_f(x, y) = \begin{pmatrix} \dfrac{\partial^2 f}{\partial x^2} & \dfrac{\partial^2 f}{\partial x\,\partial y} \\[1.2ex] \dfrac{\partial^2 f}{\partial y\,\partial x} & \dfrac{\partial^2 f}{\partial y^2} \end{pmatrix}.$$

Da nach Teil A1 die Funktion $f$ vom Typ $C^\infty$ ist, gilt nach dem Satz von Clairaut-Schwarz (Symmetrie der gemischten Ableitungen), dass
$$\frac{\partial^2 f}{\partial x\,\partial y} = \frac{\partial^2 f}{\partial y\,\partial x}.$$

### Zweite partielle Ableitungen

Wir berechnen alle vier Einträge:

- **Diagonalelement $\dfrac{\partial^2 f}{\partial x^2}$:**

  $$\frac{\partial^2 f}{\partial x^2}(x, y) = \frac{\partial}{\partial x}\bigl(\cos(x)\,\cos(y)\bigr) = -\sin(x)\,\cos(y).$$

- **Gemischtes Element $\dfrac{\partial^2 f}{\partial x\,\partial y}$:**

  $$\frac{\partial^2 f}{\partial x\,\partial y}(x, y) = \frac{\partial}{\partial y}\bigl(\cos(x)\,\cos(y)\bigr) = \cos(x)\,\bigl(-\sin(y)\bigr) = -\cos(x)\,\sin(y).$$

- **Gemischtes Element $\dfrac{\partial^2 f}{\partial y\,\partial x}$ (überprüfung):**

  $$\frac{\partial^2 f}{\partial y\,\partial x}(x, y) = \frac{\partial}{\partial x}\bigl(-\sin(x)\,\sin(y)\bigr) = -\cos(x)\,\sin(y).$$

  Dies stimmt überein mit $\dfrac{\partial^2 f}{\partial x\,\partial y}$, wie erwartet.

- **Diagonalelement $\dfrac{\partial^2 f}{\partial y^2}$:**

  $$\frac{\partial^2 f}{\partial y^2}(x, y) = \frac{\partial}{\partial y}\bigl(-\sin(x)\,\sin(y)\bigr) = -\sin(x)\,\cos(y).$$

### Ergebnis: Hessische Matrix

$$H_f(x, y) = \begin{pmatrix} -\sin(x)\,\cos(y) & -\cos(x)\,\sin(y) \\[1ex] -\cos(x)\,\sin(y) & -\sin(x)\,\cos(y) \end{pmatrix}.$$

---

## Zusammenfassung

Für alle $(x, y) \in (-3, 3) \times (-3, 3)$ gilt:

$$\boxed{\;\nabla f(x, y) = \begin{pmatrix} \cos(x)\,\cos(y) \\ -\sin(x)\,\sin(y) \end{pmatrix}\;}$$

$$\boxed{\;H_f(x, y) = \begin{pmatrix} -\sin(x)\,\cos(y) & -\cos(x)\,\sin(y) \\ -\cos(x)\,\sin(y) & -\sin(x)\,\cos(y) \end{pmatrix}\;}$$

$\quad\blacksquare$

## Earlier part 3

## Question A3 (2 points)

Finden Sie die kritischen Punkte von $f$.

## How to submit

Write your complete answer to `/app/answers/A3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Lösung A3: Kritische Punkte von $f$

Gegeben ist $f: (-3, 3) \times (-3, 3) \to \mathbb{R}$ mit
$$f(x, y) = \sin(x)\,\cos(y).$$

Ein kritischer Punkt von $f$ ist ein Punkt $(x, y)$ im Definitionsbereich, an dem der Gradient verschwindet:
$$\nabla f(x, y) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.$$

Aus Teil A2 kennen wir den Gradienten:
$$\nabla f(x, y) = \begin{pmatrix} \cos(x)\,\cos(y) \\[1ex] -\sin(x)\,\sin(y) \end{pmatrix}.$$

Damit müssen wir das folgende Gleichungssystem lösen:
$$\tag{I} \cos(x)\,\cos(y) = 0, \qquad \tag{II} -\sin(x)\,\sin(y) = 0.$$

---

## Fallunterscheidung

**Aus (I)** folgt: $\cos(x) = 0$ **oder** $\cos(y) = 0$.
**Aus (II)** folgt: $\sin(x) = 0$ **oder** $\sin(y) = 0$.

Es gibt drei Fälle zu betrachten.

---

### Fall 1: $\cos(x) = 0$ und $\sin(x) = 0$

Dies ist unmöglich, denn $\cos^2(x) + \sin^2(x) = 1$ für alle $x \in \mathbb{R}$. Es gibt kein $x$, für das sowohl $\cos(x) = 0$ als auch $\sin(x) = 0$ gilt. **Keine Lösungen.**

---

### Fall 2: $\cos(x) = 0$ und $\sin(y) = 0$

- $\cos(x) = 0 \;\Rightarrow\; x = \frac{\pi}{2} + k\pi$ für $k \in \mathbb{Z}$.

  Im Intervall $(-3, 3)$:
  - $k = 0$: $x = \frac{\pi}{2} \approx 1{,}57 \in (-3, 3)$ ✓
  - $k = -1$: $x = -\frac{\pi}{2} \approx -1{,}57 \in (-3, 3)$ ✓
  - $k = 1$: $x = \frac{3\pi}{2} \approx 4{,}71 \notin (-3, 3)$ ✗
  - $k = -2$: $x = -\frac{3\pi}{2} \approx -4{,}71 \notin (-3, 3)$ ✗

  Also $x \in \left\{-\dfrac{\pi}{2},\;\dfrac{\pi}{2}\right\}$.

- $\sin(y) = 0 \;\Rightarrow\; y = k\pi$ für $k \in \mathbb{Z}$.

  Im Intervall $(-3, 3)$:
  - $k = 0$: $y = 0 \in (-3, 3)$ ✓
  - $k = 1$: $y = \pi \approx 3{,}14 \notin (-3, 3)$ ✗
  - $k = -1$: $y = -\pi \approx -3{,}14 \notin (-3, 3)$ ✗

  Also $y = 0$.

**Lösungen in diesem Fall:**
$$\left(\frac{\pi}{2},\; 0\right) \quad \text{und} \quad \left(-\frac{\pi}{2},\; 0\right).$$

---

### Fall 3: $\cos(y) = 0$ und $\sin(x) = 0$

- $\cos(y) = 0 \;\Rightarrow\; y = \frac{\pi}{2} + k\pi$ für $k \in \mathbb{Z}$.

  Im Intervall $(-3, 3)$:
  - $k = 0$: $y = \frac{\pi}{2} \approx 1{,}57 \in (-3, 3)$ ✓
  - $k = -1$: $y = -\frac{\pi}{2} \approx -1{,}57 \in (-3, 3)$ ✓
  - $k = 1$: $y = \frac{3\pi}{2} \approx 4{,}71 \notin (-3, 3)$ ✗
  - $k = -2$: $y = -\frac{3\pi}{2} \approx -4{,}71 \notin (-3, 3)$ ✗

  Also $y \in \left\{-\dfrac{\pi}{2},\;\dfrac{\pi}{2}\right\}$.

- $\sin(x) = 0 \;\Rightarrow\; x = k\pi$ für $k \in \mathbb{Z}$.

  Im Intervall $(-3, 3)$:
  - $k = 0$: $x = 0 \in (-3, 3)$ ✓
  - $k = 1$: $x = \pi \approx 3{,}14 \notin (-3, 3)$ ✗
  - $k = -1$: $x = -\pi \approx -3{,}14 \notin (-3, 3)$ ✗

  Also $x = 0$.

**Lösungen in diesem Fall:**
$$\left(0,\; \frac{\pi}{2}\right) \quad \text{und} \quad \left(0,\; -\frac{\pi}{2}\right).$$

---

## Ergebnis

Die kritischen Punkte von $f$ auf $(-3, 3) \times (-3, 3)$ sind:

$$\boxed{
\begin{aligned}
&\left(\frac{\pi}{2},\; 0\right), &&\left(-\frac{\pi}{2},\; 0\right), &&\left(0,\; \frac{\pi}{2}\right), &&\left(0,\; -\frac{\pi}{2}\right).
\end{aligned}
}$$

$\quad\blacksquare$
