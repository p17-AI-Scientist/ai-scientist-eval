You are taking a written university "Wahrscheinlichkeit und Statistik" exam.

# Problem 4 (10 points)

## Problem context

Wir haben einen Würfel mit sechs Seiten und wir vermuten, dass der Würfel gezinkt ist und eher auf der sechs landet. Also machen wir ein Experiment, in dem wir zehn mal Würfeln und jeweils beobachten wie er landet. Gehen Sie davon aus, dass alle Würfe unabhängig voneinander sind und dass die Wahrscheinlichkeiten eine 1,2,3,4 oder 5 zu Würfeln gleich sind. Sei $X_i = 1$, wenn der $i$-te Wurf eine sechs ist, und sonst gleich 0.
Wir haben die folgenden Ergebnisse erhalten:

| Wurf $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $x_i$ | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |

Die Verteilungsfunktion der gegebenen Binomialverteilung in Tabelle 1 kann als Hilfsmittel verwendet werden.

Tabelle 1: Verteilungsfunktion für $X \sim Bin(k \mid p, n)$ mit $n = 10$ und $p = \frac{1}{6}$, gerundet

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $P_p[X \leq k]$ | 0.161 | 0.484 | 0.775 | 0.930 | 0.984 | 0.997 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |

## Question A (9 points)

Führen Sie einen Test zum Signifikanzniveau $\alpha = 1\%$ durch, um festzustellen, ob der Würfel gezinkt ist.
Geben Sie folgendes an:

i. das Modell,
ii. die Nullhypothese,
iii. die Alternativhypothese,
iv. die Teststatistik,

**Hinweis:** Betrachten Sie den Likelihood-Quotienten
$$R(x_1, \dots, x_n, \theta_0, \theta_A) := \frac{L(x_1, \dots, x_n, \theta_0)}{L(x_1, \dots, x_n, \theta_A)},$$
wo $L(x_1, \dots, x_n, \theta) = P_\theta[X_1 = x_1, \dots, X_n = x_n]$.

v. die Verteilung der Teststatistik unter der Nullhypothese,
vi. den Verwerfungsbereich,
vii. den beobachteten Wert der Teststatistik, sowie
viii. den Testentscheid.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
