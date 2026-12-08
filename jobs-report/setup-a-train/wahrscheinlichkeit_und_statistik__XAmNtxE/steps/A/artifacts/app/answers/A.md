### i. Modell
Sei \(p\in(0,1)\) die Wahrscheinlichkeit, mit dem Würfel eine Sechs zu würfeln. Die fünf anderen Augenzahlen seien gleich wahrscheinlich, also
\[
P(1)=\cdots=P(5)=\frac{1-p}{5},\qquad P(6)=p.
\]
Äquivalent modellieren wir
\[
X_1,\dots,X_{10}\overset{\text{i.i.d.}}{\sim}\mathrm{Ber}(p),
\]
wobei \(X_i=1\) bedeutet, dass der \(i\)-te Wurf eine Sechs ist, und \(X_i=0\) sonst.

### ii. Nullhypothese
\[
H_0:\ p=\frac16.
\]
Der Würfel ist fair bzw. zeigt keine erhöhte Sechserwahrscheinlichkeit.

### iii. Alternativhypothese
Wegen der Vermutung, dass der Würfel eher auf der Sechs landet,
\[
H_A:\ p>\frac16.
\]

### iv. Teststatistik
Für \(S=\sum_{i=1}^{10}X_i\), also die Anzahl der Sechsen, gilt
\[
L(p)=P_p(X_1=x_1,\dots,X_{10}=x_{10})
=p^S(1-p)^{10-S}
\]
(bis auf einen von \(p\) unabhängigen Faktor). Der Likelihood-Quotient für \(p_A> \frac16\) ist
\[
R=\frac{L(1/6)}{L(p_A)}
=
\frac{(1/6)^S(5/6)^{10-S}}{p_A^S(1-p_A)^{10-S}}.
\]
Wegen \(p_A>\frac16\) ist \(R\) streng fallend in \(S\). Ein Test, der \(H_0\) für kleine Werte von \(R\) verwirft, ist daher äquivalent zu einem Test, der für große Werte von
\[
S=\sum_{i=1}^{10}X_i
\]
verwirft. Wir verwenden also als Teststatistik die Anzahl der Sechsen \(S\) bzw. äquivalent den Likelihood-Quotienten \(R\).

### v. Verteilung der Teststatistik unter \(H_0\)
Unter \(H_0\) ist
\[
S\sim \mathrm{Bin}\left(10,\frac16\right).
\]
Also
\[
P_{H_0}(S=k)=\binom{10}{k}\left(\frac16\right)^k\left(\frac56\right)^{10-k},
\qquad k=0,1,\dots,10.
\]
Die kumulierten Wahrscheinlichkeiten sind in Tabelle 1 gegeben.

### vi. Verwerfungsbereich
Es ist ein einseitiger oberer Test durchzuführen. Aus Tabelle 1:
\[
P_{H_0}(S\ge 5)=1-P_{H_0}(S\le 4)=1-0.984=0.016>0.01,
\]
aber
\[
P_{H_0}(S\ge 6)=1-P_{H_0}(S\le 5)=1-0.997=0.003\le 0.01.
\]
Somit ist der Verwerfungsbereich zum Niveau \(\alpha=0.01\)
\[
V=\{S\ge 6\},
\]
d.h. man verwirft \(H_0\), wenn in 10 Würfen mindestens sechs Sechsen auftreten. Das tatsächliche Niveau ist \(0.003\le 0.01\).

Für die äquivalente Likelihood-Quotienten-Statistik ist \(V=\{R\le r_6\}\) mit
\[
r_6=\frac{(1/6)^6(5/6)^4}{(3/5)^6(2/5)^4}\approx 0.00865.
\]

### vii. Beobachteter Wert der Teststatistik
Die beobachtete Anzahl Sechsen ist
\[
S_{\mathrm{obs}}
=0+0+1+0+1+1+0+1+0+0
=4.
\]
Mit dem geschätzten Alternativparameter \(\hat p_A=S/10=4/10=0.4\) ergibt sich der beobachtete Likelihood-Quotient
\[
R_{\mathrm{obs}}
=
\frac{(1/6)^4(5/6)^6}{(0.4)^4(0.6)^6}
=
\frac{(1/6)^4(5/6)^6}{(2/5)^4(3/5)^6}
\approx 0.216.
\]

### viii. Testentscheid
Wegen
\[
S_{\mathrm{obs}}=4<6
\]
bzw.
\[
R_{\mathrm{obs}}\approx 0.216>0.00865
\]
liegt der beobachtete Wert nicht im Verwerfungsbereich. Also wird \(H_0\) zum Signifikanzniveau \(1\%\) nicht verworfen.

Der \(p\)-Wert für \(S_{\mathrm{obs}}=4\) ist
\[
P_{H_0}(S\ge 4)=1-P_{H_0}(S\le 3)=1-0.930=0.070>0.01.
\]
Es gibt somit auf dem \(1\%\)-Niveau keine ausreichende Evidenz dafür, dass der Würfel übermäßig oft eine Sechs zeigt.
