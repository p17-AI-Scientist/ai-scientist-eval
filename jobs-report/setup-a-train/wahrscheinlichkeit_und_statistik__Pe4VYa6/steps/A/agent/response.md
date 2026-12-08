

**i. Modell**
Seien $X_1, \dots, X_{10}$ die unabhängigen und identisch verteilten Zufallsvariablen, die den Wurf $i$ kodieren ($X_i = 1$ bei Sechs, $X_i = 0$ sonst). Es gilt $X_i \sim \text{Bernoulli}(p)$ mit der unbekannten Erfolgswahrscheinlichkeit $p = P(\text{Sechs}) \in [0,1]$. Die Summe $T = \sum_{i=1}^{10} X_i$ ist eine suffiziente Statistik für $p$ und folgt unter jedem $p$ der Binomialverteilung $T \sim \text{Bin}(n=10, p)$.

**ii. Nullhypothese**
Die Nullhypothese beschreibt den fairen Würfel (bzw. keinen systematischen Vorteil der Sechs):
$$H_0: p = \frac{1}{6}$$

**iii. Alternativhypothese**
Da vermutet wird, dass der Würfel gezinkt ist und eher auf der sechs landet, wählen wir einen einseitigen Test:
$$H_1: p > \frac{1}{6}$$

**iv. Teststatistik**
Wir betrachten den Likelihood-Quotienten für ein festes $p_A > 1/6$ (entspricht $\theta_A > \theta_0$):
$$
R = \frac{L(1/6)}{L(p_A)} = \frac{\binom{10}{T}(1/6)^T(5/6)^{10-T}}{\binom{10}{T}p_A^T(1-p_A)^{10-T}} = \left(\frac{1/6}{p_A}\right)^T \left(\frac{5/6}{1-p_A}\right)^{10-T}.
$$
Da $p_A > 1/6$ gilt, ist der erste Faktor $<1$ und der zweite Faktor $>1$. Die Funktion $R(T)$ ist daher strikt monoton fallend in $T$. Ein Test, der für kleine Werte von $R$ (starke Ablehnung von $H_0$ zugunsten von $H_1$) verwirft, ist äquivalent zu einem Test, der für große Werte der Suffizienzstatistik $T$ verwirft. Wir wählen daher als Teststatistik:
$$T = \sum_{i=1}^{10} X_i$$

**v. Verteilung der Teststatistik unter der Nullhypothese**
Unter $H_0$ gilt $p = 1/6$. Somit folgt die Teststatistik der diskreten Binomialverteilung:
$$T \mid H_0 \sim \text{Bin}\left(n=10, \, p=\frac{1}{6}\right)$$

**vi. Verwerfungsbereich**
Gesucht ist ein kritischer Wert $c$, sodass die Irrtumswahrscheinlichkeit 1. Art höchstens $\alpha = 0.01$ beträgt:
$$P_{H_0}(T \geq c) \leq 0.01 \quad \Leftrightarrow \quad P_{H_0}(T \leq c-1) \geq 0.99.$$
Aus Tabelle 1 ($p=1/6$) entnehmen wir die kumulierte Wahrscheinlichkeit:
- $P(T \leq 4) = 0.984 < 0.99$
- $P(T \leq 5) = 0.997 \geq 0.99$

Es folgt $c-1 = 5 \Rightarrow c = 6$. Überprüfung: $P_{H_0}(T \geq 6) = 1 - P(T \leq 5) = 1 - 0.997 = 0.003 \leq 0.01$. Der Verwerfungsbereich lautet somit:
$$V = \{ t \in \mathbb{N}_0 \mid t \geq 6 \}$$

**vii. Beobachteter Wert der Teststatistik**
Aus den experimentellen Daten ergibt sich:
$$t_{\text{obs}} = \sum_{i=1}^{10} x_i = 0 + 0 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 0 = 4$$

**viii. Testentscheid**
Da der beobachtete Wert $t_{\text{obs}} = 4$ nicht im Verwerfungsbereich $V$ liegt ($4 < 6$), wird die Nullhypothese zum Signifikanzniveau $\alpha = 1\%$ **nicht verworfen**. Es besteht auf Basis dieser Stichprobe kein statistisch signifikanter Hinweis dafür, dass der Würfel zugunsten der Sechs gezinkt ist.