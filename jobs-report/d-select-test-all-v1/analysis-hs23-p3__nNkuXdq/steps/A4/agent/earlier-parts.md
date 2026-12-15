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

### Lösung:

Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist eine Komposition der Funktionen $\sin(x)$ und $\cos(y)$. Beide Funktionen sind bekanntlich unendlich oft differenzierbar, d. h., sie gehören der Klasse $C^\infty$ an.

1. **Differenzierbarkeit von $\sin(x)$ und $\cos(y)$**:
   - Die Ableitung von $\sin(x)$ ist $\cos(x)$, und die Ableitung von $\cos(y)$ ist $-\sin(y)$. Beide Ableitungen existieren und sind ebenfalls unendlich oft differenzierbar.
   - Da die Ableitungen von $\sin(x)$ und $\cos(y)$ ebenfalls unendlich oft differenzierbar sind, folgt, dass $\sin(x)$ und $\cos(y)$ zu $C^\infty$ gehören.

2. **Produktregel**:
   - Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist ein Produkt der Funktionen $\sin(x)$ und $\cos(y)$. Nach der Produktregel ist die Ableitung eines Produkts zweier Funktionen $u(x)$ und $v(x)$ gegeben durch $u'(x)v(x) + u(x)v'(x)$. Da sowohl $\sin(x)$ als auch $\cos(y)$ unendlich oft differenzierbar sind, ist auch ihr Produkt unendlich oft differenzierbar.

3. **Schlussfolgerung**:
   - Da $f(x, y)$ als Produkt zweier $C^\infty$-Funktionen dargestellt werden kann und die Produktregel die Differenzierbarkeit erhält, folgt, dass $f(x, y)$ ebenfalls eine $C^\infty$-Funktion ist.

**Antwort**: Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist eine $C^\infty$-Funktion, da sie als Produkt zweier unendlich oft differenzierbarer Funktionen dargestellt werden kann und die Produktregel die Differenzierbarkeit erhält.

## Earlier part 2

## Question A2 (2 points)

Berechnen Sie für alle $(x, y)$ im Definitionsbereich von $f$ den Gradienten und die Hessische von $f$.

## How to submit

Write your complete answer to `/app/answers/A2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

### Lösung:

Die Funktion $f(x, y) = \sin(x) \cos(y)$ ist eine $C^\infty$-Funktion, wie in Teil A1 gezeigt wurde. Wir berechnen nun den Gradienten und die Hessische von $f$.

#### Gradient

Der Gradient von $f$ ist gegeben durch:

$$\nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = (\cos(x) \cos(y), -\sin(x) \sin(y))$$. 

#### Hessische

Die Hessische von $f$ ist gegeben durch:

$$H(f) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix} = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix}$$. 

### Antwort:

- **Gradient**: $\\nabla f = (\\cos(x) \\cos(y), -\\sin(x) \\sin(y))$
- **Hessische**: $H(f) = \\begin{pmatrix} -\\sin(x) \\cos(y) & -\\cos(x) \\sin(y) \\\\ -\\cos(x) \\sin(y) & -\\sin(x) \\cos(y) \\end{pmatrix}$

## Earlier part 3

## Question A3 (2 points)

Finden Sie die kritischen Punkte von $f$.

## How to submit

Write your complete answer to `/app/answers/A3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

### Lösung:

Um die kritischen Punkte der Funktion $f(x, y) = \sin(x) \cos(y)$ zu finden, müssen wir die Stellen bestimmen, an denen der Gradient von $f$ verschwindet. Der Gradient von $f$ wurde in Teil A2 berechnet als:

$$\nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = (\cos(x) \cos(y), -\sin(x) \sin(y))$$. 

Kritische Punkte treten auf, wenn beide partiellen Ableitungen null sind:

1. $\frac{\partial f}{\partial x} = \cos(x) \cos(y) = 0$
2. $\frac{\partial f}{\partial y} = -\sin(x) \sin(y) = 0$

Wir lösen diese Gleichungen schrittweise.

### Schritt 1: Lösen von $\cos(x) \cos(y) = 0$

Diese Gleichung impliziert, dass entweder $\cos(x) = 0$ oder $\cos(y) = 0$.

- Wenn $\cos(x) = 0$, dann $x = \frac{\pi}{2} + k\pi$ für jede ganze Zahl $k$.
- Wenn $\cos(y) = 0$, dann $y = \frac{\pi}{2} + l\pi$ für jede ganze Zahl $l$.

### Schritt 2: Lösen von $-\sin(x) \sin(y) = 0$

Diese Gleichung impliziert, dass entweder $\sin(x) = 0$ oder $\sin(y) = 0$.

- Wenn $\sin(x) = 0$, dann $x = k\pi$ für jede ganze Zahl $k$.
- Wenn $\sin(y) = 0$, dann $y = l\pi$ für jede ganze Zahl $l$.

### Schritt 3: Finden der Schnittmenge der Lösungen

Wir müssen $(x, y)$ finden, sodass beide Bedingungen gleichzeitig erfüllt sind.

1. **Fall 1**: $\cos(x) = 0$ und $\sin(x) = 0$
   - $\cos(x) = 0$ impliziert $x = \frac{\pi}{2} + k\pi$.
   - $\sin(x) = 0$ impliziert $x = k\pi$.
   - Die einzige Lösung, die beide erfüllt, ist $x = 0$ (wenn $k = 0$).
   
   Allerdings erfüllt $x = 0$ nicht $\cos(x) = 0$, weil $\cos(0) = 1 \neq 0$. Daher gibt es in diesem Fall keine Lösung.

2. **Fall 2**: $\cos(x) = 0$ und $\sin(y) = 0$
   - $\cos(x) = 0$ impliziert $x = \frac{\pi}{2} + k\pi$.
   - $\sin(y) = 0$ impliziert $y = l\pi$.
   
   Daher sind die kritischen Punkte in diesem Fall $\left( \frac{\pi}{2} + k\pi, l\pi \right)$ für jede ganze Zahl $k$ und $l$.

3. **Fall 3**: $\cos(y) = 0$ und $\sin(x) = 0$
   - $\cos(y) = 0$ impliziert $y = \frac{\pi}{2} + l\pi$.
   - $\sin(x) = 0$ impliziert $x = k\pi$.
   
   Daher sind die kritischen Punkte in diesem Fall $\left( k\pi, \frac{\pi}{2} + l\pi \right)$ für jede ganze Zahl $k$ und $l$.

4. **Fall 4**: $\cos(y) = 0$ und $\sin(y) = 0$
   - $\cos(y) = 0$ impliziert $y = \frac{\pi}{2} + l\pi$.
   - $\sin(y) = 0$ impliziert $y = l\pi$.
   - Die einzige Lösung, die beide erfüllt, ist $y = 0$ (wenn $l = 0$).
   
   Allerdings erfüllt $y = 0$ nicht $\cos(y) = 0$, weil $\cos(0) = 1 \neq 0$. Daher gibt es in diesem Fall keine Lösung.

### Schlussfolgerung

Die kritischen Punkte von $f$ sind alle Punkte $(x, y)$, für die entweder:
- $x = \frac{\pi}{2} + k\pi$ und $y = l\pi$ für jede ganze Zahl $k$ und $l$, oder
- $x = k\pi$ und $y = \frac{\pi}{2} + l\pi$ für jede ganze Zahl $k$ und $l$.

### Antwort

Die kritischen Punkte von $f$ sind alle Punkte $(x, y)$, sodass:
- $x = \frac{\pi}{2} + k\pi$ und $y = l\pi$ für jede ganze Zahl $k$ und $l$, oder
- $x = k\pi$ und $y = \frac{\pi}{2} + l\pi$ für jede ganze Zahl $k$ und $l$.
