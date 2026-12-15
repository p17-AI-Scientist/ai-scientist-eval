# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Analysis" exam.

# Problem 5 (8 points)

## Problem context

Betrachten Sie die Differentialgleichung
$$y' + x^\alpha y = 0$$
Hier ist $\alpha$ ein reeller Parameter, und $y$ die gesuchte Funktion.

## Question A1 (2 points)

Finden Sie, in Abhängigkeit von $\alpha$, alle reellwertigen Lösungen $(0, \infty) \to \mathbb{R}$ der Differentialgleichung.

## How to submit

Write your complete answer to `/app/answers/A1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Lösung zu A1

Gegeben ist die Differentialgleichung
$$y'(x) + x^{\alpha} \, y(x) = 0,\qquad x \in (0,\infty),$$
wobei $\alpha \in \mathbb{R}$ ein reeller Parameter ist. Wir suchen alle reellwertigen Lösungen $y : (0,\infty) \to \mathbb{R}$.

---

## Vorgehen

Die Gleichung ist eine lineare, homogene Differentialgleichung erster Ordnung. Sie lässt sich äquivalent als Trennung der Variablen oder mittels eines integrierenden Faktors lösen. Wir führen die Fallunterscheidung durch, da das Integral von $x^{\alpha}$ bei $\alpha = -1$ anders aussieht.

Beachte: Auf dem Intervall $(0,\infty)$ ist $x^{\alpha} = \exp(\alpha \ln x)$ für jedes $\alpha \in \mathbb{R}$ wohldefiniert und stetig (sogar $C^\infty$). Daher ist die Differentialgleichung für alle $\alpha \in \mathbb{R}$ auf ganz $(0,\infty)$ wohldefiniert. Der Triviallösung $y \equiv 0$ ist stets eine Lösung. Wir bestimmen nun alle Lösungen.

---

## Fall 1: $\alpha \neq -1$

**Methode 1 — Trennung der Variablen.** Sei $y : (0,\infty) \to \mathbb{R}$ eine Lösung. Die Identität $y \equiv 0$ ist offensichtlich eine Lösung. Sei nun $y$ eine beliebige Lösung. Angenommen $y$ ist nicht identisch Null. Dann gibt es ein $x_0 \in (0,\infty)$ mit $y(x_0) \neq 0$. Aufgrund der Stetigkeit von $y$ (jede Lösung einer linearen homogenen DGL ist $C^1$) ist $y$ in einer Umgebung $U$ von $x_0$ nicht null. In $U$ gilt

$$\frac{y'(x)}{y(x)} = -x^{\alpha}.$$

Integrieren von $x_0$ bis $x$ liefert

$$\ln|y(x)| - \ln|y(x_0)| = -\int_{x_0}^{x} t^{\alpha}\, dt.$$

Da $\alpha \neq -1$, ist

$$\int_{x_0}^{x} t^{\alpha}\, dt = \frac{x^{\alpha+1} - x_0^{\alpha+1}}{\alpha+1}.$$

Somit

$$\ln|y(x)| = \ln|y(x_0)| - \frac{x^{\alpha+1} - x_0^{\alpha+1}}{\alpha+1}.$$

Setzt man $C_0 = \operatorname{sgn}(y(x_0)) \cdot |y(x_0)| \cdot \exp\!\left(\frac{x_0^{\alpha+1}}{\alpha+1}\right)$, so folgt

$$y(x) = C \cdot \exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right)$$

mit einer Konstanten $C \in \mathbb{R}$. Da die rechte Seite auf ganz $(0,\infty)$ wohldefiniert und $C^1$ ist, ist dies tatsächlich eine Lösung auf dem gesamten Intervall $(0,\infty)$. Für $C = 0$ erhält man die Triviallösung.

**Methode 2 — Integrierender Faktor.** Man berechnet den integrierenden Faktor

$$\mu(x) = \exp\!\left(\int x^{\alpha}\, dx\right) = \exp\!\left(\frac{x^{\alpha+1}}{\alpha+1}\right).$$

Multiplikation der DGL mit $\mu$ ergibt

$$\bigl(\mu(x) \, y(x)\bigr)' = 0.$$

Somit ist $\mu(x)\, y(x) = C$ für eine Konstante $C \in \mathbb{R}$, d. h.

$$y(x) = C \cdot \exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).$$

**Ergebnis für $\alpha \neq -1$:**

$$\boxed{\,y(x) = C \cdot \exp\!\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right),\qquad C \in \mathbb{R}\,}$$

---

## Fall 2: $\alpha = -1$

Hier lautet die Differentialgleichung

$$y'(x) + \frac{1}{x}\, y(x) = 0,\qquad x \in (0,\infty).$$

**Methode — Integrierender Faktor.** Der integrierende Faktor ist

$$\mu(x) = \exp\!\left(\int \frac{1}{x}\, dx\right) = \exp(\ln x) = x \qquad (x > 0).$$

Multiplikation mit $\mu$ liefert

$$\bigl(x \cdot y(x)\bigr)' = 0.$$

Somit $x \cdot y(x) = C$ für $C \in \mathbb{R}$, also

$$y(x) = \frac{C}{x}.$$

Man verifiziert direkt: Für $y(x) = \dfrac{C}{x}$ ist $y'(x) = -\dfrac{C}{x^2}$, und

$$y'(x) + \frac{1}{x} \cdot y(x) = -\frac{C}{x^2} + \frac{C}{x^2} = 0.$$

**Ergebnis für $\alpha = -1$:**

$$\boxed{\,y(x) = \dfrac{C}{x},\qquad C \in \mathbb{R}\,}$$

---

## Zusammenfassung

Alle reellwertigen Lösungen $y : (0,\infty) \to \mathbb{R}$ der Differentialgleichung $y' + x^{\alpha}y = 0$ sind:

$$
y(x) = \begin{cases}
\displaystyle C \cdot \exp\!\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \alpha \neq -1, \\[3ex]
\displaystyle \dfrac{C}{x}, & \alpha = -1,
\end{cases}
$$

wobei $C \in \mathbb{R}$ eine beliebige reelle Konstante ist.

In jedem Fall bildet die Menge der Lösungen einen eindimensionalen reellen Vektorraum (der von der gewählten Basislösung aufgespannt wird).

---

## Verifikation

Für $\alpha \neq -1$: Es gilt

$$\frac{d}{dx}\exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right) = \exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right) \cdot \left(-\frac{(\alpha+1)x^{\alpha}}{\alpha+1}\right) = -x^{\alpha} \cdot \exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right),$$

also ist $y' + x^{\alpha}y = 0$.

Für $\alpha = -1$: Mit $y(x) = \dfrac{C}{x}$ ist $y'(x) = -\dfrac{C}{x^2}$, und

$$y'(x) + \frac{1}{x}\cdot y(x) = -\frac{C}{x^2} + \frac{C}{x^2} = 0.\quad \square$$
