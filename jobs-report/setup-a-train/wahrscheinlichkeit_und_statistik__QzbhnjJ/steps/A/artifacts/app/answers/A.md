Sei \(\theta=P(X_i=1)=P(\text{Sechs})\) und seien die Wahrscheinlichkeiten der übrigen Seiten gleich. Dann gilt
\[
P_\theta(\{6\})=\theta,\qquad 
P_\theta(\{1\})=\cdots=P_\theta(\{5\})=\frac{1-\theta}{5}.
\]
Für die Indikatoren folgt
\[
X_1,\dots,X_{10}\mid \theta \overset{\text{i.i.d.}}{\sim}\mathrm{Bernoulli}(\theta).
\]
Das Modell ist also
\[
\left(\{0,1\}^{10},\mathcal P(\{0,1\}^{10}),\{P_\theta^{\otimes 10}:\theta\in(0,1)\}\right),
\]
wobei \(P_\theta(X_i=1)=\theta\).

Die Hypothesen sind
\[
H_0:\ \theta=\theta_0=\frac16
\]
(der Würfel ist fair bzw. nicht zugunsten der Sechs gezinkt) gegen
\[
H_A:\ \theta>\frac16
\]
(der Würfel landet eher auf der Sechs).

Sei
\[
T(\mathbf X)=\sum_{i=1}^{10}X_i
\]
die Anzahl der geworfenen Sechsen. Der Likelihood-Quotient für ein festes \(\theta_A>\theta_0\) ist
\[
R(\mathbf x;\theta_0,\theta_A)
=
\frac{L(\mathbf x;\theta_0)}{L(\mathbf x;\theta_A)}
=
\frac{\theta_0^{T}(1-\theta_0)^{10-T}}
{\theta_A^{T}(1-\theta_A)^{10-T}}.
\]
Der konstante Faktor \((1/5)^{10-T}\) aus den fünf übrigen Seiten kürzt sich. Damit ist
\[
R(\mathbf x;\theta_0,\theta_A)
=
\left(\frac{1-\theta_0}{1-\theta_A}\right)^{10}
\left(
\frac{\theta_0(1-\theta_A)}{\theta_A(1-\theta_0)}
\right)^{T}.
\]
Wegen \(\theta_A>\theta_0\) ist der Faktor
\[
\frac{\theta_0(1-\theta_A)}{\theta_A(1-\theta_0)}<1,
\]
also ist \(R\) streng fallend in \(T\). Kleine Werte von \(R\) entsprechen daher grossen Werten von \(T\). Äquivalent zur Likelihood-Quotienten-Statistik verwende ich die Teststatistik
\[
T=\sum_{i=1}^{10}X_i.
\]
Bei der generalisierten Likelihood-Quotienten-Statistik setzt man unter \(H_A\) entsprechend \(\theta_A=T/10\), sofern \(T/10>1/6\); die Monotonie und damit der Verwerfungsbereich bleiben gleich.

Unter \(H_0\) gilt
\[
T\sim \mathrm{Bin}\left(10,\frac16\right),
\]
also
\[
P_{H_0}(T=k)=\binom{10}{k}\left(\frac16\right)^k
\left(\frac56\right)^{10-k},\qquad k=0,1,\dots,10.
\]
Die Verteilung der Likelihood-Quotienten-Statistik unter \(H_0\) ist die durch diese Binomialverteilung induzierte Verteilung, da \(R\) eine monotone Funktion von \(T\) ist.

Zum Signifikanzniveau \(\alpha=0.01\) gilt mit Tabelle 1:
\[
P_{H_0}(T\ge 5)=1-P_{H_0}(T\le 4)
=1-0.984=0.016>0.01,
\]
aber
\[
P_{H_0}(T\ge 6)=1-P_{H_0}(T\le 5)
=1-0.997=0.003\le 0.01.
\]
Der exakte Wert ist
\[
P_{H_0}(T\ge 6)
=
\frac{147426}{60466176}
\approx 0.002438.
\]
Somit ist der Verwerfungsbereich
\[
V=\{T\ge 6\}
=
\left\{\sum_{i=1}^{10}x_i\ge 6\right\}.
\]
Äquivalent kann man \(V=\{R\le c\}\) schreiben, wobei \(c\) so gewählt wird, dass dies gerade \(\{T\ge6\}\) entspricht.

Der beobachtete Wert ist
\[
T_{\mathrm{obs}}
=
0+0+1+0+1+1+0+1+0+0
=
4.
\]
Falls man explizit die generalisierte Likelihood-Quotienten-Statistik mit \(\theta_A=T/10=4/10=2/5\) verwendet, ist der beobachtete Wert
\[
R_{\mathrm{obs}}
=
\frac{(1/6)^4(5/6)^6}{(2/5)^4(3/5)^6}
\approx 0.216.
\]

Wegen
\[
T_{\mathrm{obs}}=4<6
\]
fällt der beobachtete Wert nicht in den Verwerfungsbereich. Also wird \(H_0\) zum Signifikanzniveau \(1\%\) nicht verworfen. Es gibt auf dem \(1\%\)-Niveau keine signifikante Evidenz dafür, dass der Würfel zugunsten der Sechs gezinkt ist. Der \(p\)-Wert wäre hier
\[
P_{H_0}(T\ge 4)
=
1-P_{H_0}(T\le 3)
\approx 1-0.930
=
0.070>0.01.
\]
