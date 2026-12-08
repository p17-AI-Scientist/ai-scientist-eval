

**i. das Modell**  
Das Experiment besteht aus $n=10$ unabhängigen Wiederholungen eines Bernoulli-Versuchs. Die Zufallsvariable $X_i$ ist definiert als Indikator für das Ereignis „$i$-ter Wurf ist eine Sechs“:
$$X_i = \begin{cases} 1, & \text{mit Wahrscheinlichkeit } p, \\ 0, & \text{mit Wahrscheinlichkeit } 1-p. \end{cases}$$
Es gilt $X_i \sim \text{Bernoulli}(p)$ für $i=1,\dots,10$. Die Summe $T = \sum_{i=1}^{10} X_i$ ist eine hinreichende Statistik für $p$ und folgt einer Binomialverteilung:
$$T \sim \text{Bin}(10, p).$$

**ii. die Nullhypothese**  
Die Nullhypothese beschreibt den fairen Würfel (unzinkiert):
$$H_0: p = \frac{1}{6}.$$

**iii. die Alternativhypothese**  
Da vermutet wird, dass der Würfel auf die Sechs gezinkt ist, ist die Alternativhypothese einseitig nach oben gerichtet:
$$H_A: p > \frac{1}{6}.$$

**iv. die Teststatistik**  
Die Likelihood-Funktion für eine Beobachtung $x_1,\dots,x_{10}$ ist
$$L(p) = \prod_{i=1}^{10} p^{x_i}(1-p)^{1-x_i} = p^{\sum_{i=1}^{10} x_i}(1-p)^{10-\sum_{i=1}^{10} x_i} = p^T(1-p)^{10-T}.$$
Der in der Aufgabenstellung geforderte Likelihood-Quotient für $p_0 = 1/6$ und $p_A \in (1/6, 1]$ lautet:
$$R = \frac{L(1/6)}{L(p_A)} = \left(\frac{1/6}{p_A}\right)^T \left(\frac{5/6}{1-p_A}\right)^{10-T} = \left(\frac{1-p_A}{5p_A}\right)^T \cdot \left(\frac{5}{6}(1-p_A)\right)^{-10}.$$
Für $p_A > 1/6$ gilt $\frac{1-p_A}{5p_A} < 1$, somit ist $R$ eine streng monoton fallende Funktion von $T$. Ein Test, der $H_0$ für kleine Werte von $R$ verwirft, ist äquivalent zu einem Test, der $H_0$ für große Werte von $T$ verwirft. Wir wählen daher als Teststatistik die Anzahl der Sechsen:
$$T = \sum_{i=1}^{10} X_i.$$

**v. die Verteilung der Teststatistik unter der Nullhypothese**  
Unter $H_0: p = 1/6$ folgt die Teststatistik exakt der in Tabelle 1 angegebenen Verteilung:
$$T \sim \text{Bin}\left(10, \frac{1}{6}\right).$$

**vi. der Verwerfungsbereich**  
Gesucht ist der kritische Wert $c$, sodass die Irrtumswahrscheinlichkeit 1. Art maximal $\alpha = 0.01$ beträgt:
$$P_{H_0}(T \geq c) \leq 0.01.$$
Mit der Verteilungsfunktion $F(k) = P_{H_0}(T \leq k)$ gilt $P_{H_0}(T \geq c) = 1 - F(c-1)$. Die Bedingung lässt sich umformen zu:
$$1 - F(c-1) \leq 0.01 \iff F(c-1) \geq 0.99.$$
Aus Tabelle 1 entnehmen wir $F(4) = 0.984 < 0.99$ und $F(5) = 0.997 \geq 0.99$. Damit ist $c-1 = 5 \Rightarrow c = 6$. Der Verwerfungsbereich ist:
$$W = \{k \in \{0,1,\dots,10\} \mid k \geq 6\}.$$

**vii. der beobachtete Wert der Teststatistik**  
Aus der gegebenen Datenreihe $x = (0, 0, 1, 0, 1, 1, 0, 1, 0, 0)$ ergibt sich der empirische Wert der Teststatistik:
$$t_{\text{obs}} = \sum_{i=1}^{10} x_i = 4.$$

**viii. der Testentscheid**  
Da der beobachtete Wert $t_{\text{obs}} = 4$ nicht im Verwerfungsbereich $W$ liegt ($4 < 6$), wird die Nullhypothese $H_0$ auf dem Signifikanzniveau $\alpha = 1\%$ **nicht verworfen**. Es liegen keine statistisch signifikanten Hinweise vor, die die Vermutung stützen, dass der Würfel auf die Sechs gezinkt ist.