

**i. Modell**
Seien $X_1, \dots, X_{10}$ unabhängige Zufallsvariable mit $X_i \sim \text{Bernoulli}(p)$, wobei $p$ die (unbekannte) Wahrscheinlichkeit für den Wurf einer 6 ist. Die Teststatistik ist die Summe der beobachteten Erfolge $T = \sum_{i=1}^{10} X_i$.

**ii. Nullhypothese**
$H_0: p = p_0 = \frac{1}{6}$ (der Würfel ist fair).

**iii. Alternativhypothese**
$H_1: p > \frac{1}{6}$ (der Würfel ist zu einer 6 hin gezinkt).

**iv. Teststatistik**
Wir nutzen den im Hinweis gegebenen Likelihood-Quotienten für ein beliebiges, festes $p_A > p_0$:
$$
R = \frac{L(p_0)}{L(p_A)} = \frac{p_0^k (1-p_0)^{10-k}}{p_A^k (1-p_A)^{10-k}} 
= \left( \frac{p_0(1-p_A)}{p_A(1-p_0)} \right)^k \left( \frac{1-p_A}{1-p_0} \right)^{10},
$$
wobei $k = \sum_{i=1}^{10} x_i$. Da $p_A > p_0$ gilt, ist der Basis-Faktor $\frac{p_0(1-p_A)}{p_A(1-p_0)} < 1$, womit $R$ streng monoton fallend in $k$ ist. Ein Test, der $H_0$ verwarft, wenn $R \leq c_\alpha$, ist also äquivalent zu einem Test, der $H_0$ verwarft, wenn $k \geq k_\alpha$. Daher wählen wir als äquivalente und handhabbare Teststatistik:
$$T = \sum_{i=1}^{10} X_i.$$

**v. Verteilung der Teststatistik unter der Nullhypothese**
Unter $H_0$ folgt $T$ einer Binomialverteilung mit den Parametern $n=10$ und $p=1/6$:
$$T \sim \text{Bin}\left(10, \frac{1}{6}\right).$$

**vi. Verwerfungsbereich**
Da $H_1: p > 1/6$ lautet, ist der Verwerfungsbereich rechtsseitig: $K = \{k \in \{0,\dots,10\} \mid k \geq c\}$. Das Signifikanzniveau $\alpha = 0.01$ verlangt:
$$P_{H_0}(T \geq c) \leq 0.01 \iff 1 - P_{H_0}(T \leq c-1) \leq 0.01 \iff P_{H_0}(T \leq c-1) \geq 0.99.$$
Aus Tabelle 1 entnehmen wir:
- $P_{H_0}(T \leq 4) = 0.984 < 0.99$
- $P_{H_0}(T \leq 5) = 0.997 \geq 0.99$
Somit ist $c-1 = 5 \Rightarrow c = 6$. Der Verwerfungsbereich lautet:
$$K = \{6, 7, 8, 9, 10\}.$$

**vii. Beobachteter Wert der Teststatistik**
Aus der Tabelle der Rohdaten $x = (0,0,1,0,1,1,0,1,0,0)$ ergibt sich:
$$t_{\text{obs}} = \sum_{i=1}^{10} x_i = 0+0+1+0+1+1+0+1+0+0 = 4.$$

**viii. Testentscheid**
Da der beobachtete Wert $t_{\text{obs}} = 4$ nicht im Verwerfungsbereich $K$ liegt ($4 < 6$), wird die Nullhypothese $H_0$ auf dem Signifikanzniveau $\alpha = 1\%$ nicht verworfen. Es liegt kein statistisch signifikanter Hinweis dafür vor, dass der Würfel zu einer 6 hin gezinkt ist.