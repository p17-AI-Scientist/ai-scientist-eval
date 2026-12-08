

# Lösung zu Aufgabe A4

Gesucht ist der Flächeninhalt der Schnittmenge $A \cap B$ mit
$$A = \{(x, y) \in \mathbb{R}^2 \mid xy \leq 1\}, \quad B = [0, e] \times [-e, e].$$

Der Flächeninhalt berechnet sich durch das Doppelintegral über die charakteristische Funktion des Bereichs $A \cap B$:
$$\text{Fläche}(A \cap B) = \iint_{A \cap B} 1 \, \mathrm{d}A = \int_0^e \int_{-e}^{\min(e, \, 1/x)} 1 \, \mathrm{d}y \, \mathrm{d}x.$$
(Die Stelle $x=0$ hat Lebesgue-Maß null und geht im Riemann-Integral spurlos unter; für $x>0$ gilt $xy \leq 1 \iff y \leq 1/x$.)

**Analyse des y-Bereichs:**
Für ein festes $x \in (0, e]$ wird das obere Integrationslimit durch die Bedingung $y \leq 1/x$ und die Randbedingung $y \leq e$ bestimmt, also durch $\min(e, 1/x)$. Das untere Limit ist stets $-e$.
Der Wechsel des Minimums erfolgt an der Stelle, an der $e = 1/x$, also bei $x = 1/e$. Da $0 < 1/e < e$, zerlegen wir das Integral in zwei Teile:

1. Für $x \in [0, 1/e]$ gilt $1/x \geq e$, somit $\min(e, 1/x) = e$.
2. Für $x \in [1/e, e]$ gilt $1/x \leq e$, somit $\min(e, 1/x) = 1/x$.

**Berechnung der Integrale:**
$$
\begin{aligned}
\text{Fläche} &= \int_0^{1/e} \bigl(e - (-e)\bigr) \, \mathrm{d}x + \int_{1/e}^e \left(\frac{1}{x} - (-e)\right) \, \mathrm{d}x \\
&= \int_0^{1/e} 2e \, \mathrm{d}x + \int_{1/e}^e \left(\frac{1}{x} + e\right) \, \mathrm{d}x.
\end{aligned}
$$

Erster Term:
$$\int_0^{1/e} 2e \, \mathrm{d}x = 2e \cdot \left[x\right]_0^{1/e} = 2e \cdot \frac{1}{e} = 2.$$

Zweiter Term:
$$
\begin{aligned}
\int_{1/e}^e \left(\frac{1}{x} + e\right) \, \mathrm{d}x &= \Bigl[ \ln|x| + ex \Bigr]_{1/e}^e \\
&= (\ln e + e^2) - \left(\ln\left(\frac{1}{e}\right) + e \cdot \frac{1}{e}\right) \\
&= (1 + e^2) - (-1 + 1) \\
&= 1 + e^2.
\end{aligned}
$$

**Gesamtergebnis:**
$$\text{Fläche}(A \cap B) = 2 + (1 + e^2) = e^2 + 3.$$

\textbf{Antwort:} Der Flächeninhalt der Schnittmenge beträgt $e^2 + 3$.