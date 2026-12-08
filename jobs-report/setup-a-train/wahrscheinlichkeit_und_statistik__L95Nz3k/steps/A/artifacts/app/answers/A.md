# Lösung zu Problem 4

Sei \(\theta=P(\text{Sechs})\). Für einen Wurf \(W_i\in\{1,\dots,6\}\) setzen wir
\[
P_\theta(W_i=j)=
\begin{cases}
\theta, & j=6,\\[2mm]
\dfrac{1-\theta}{5}, & j=1,\dots,5,
\end{cases}
\]
und nehmen die Würfe als unabhängig an. Die Indikatoren \(X_i=\mathbf 1_{\{W_i=6\}}\) sind dann unter \(P_\theta\) unabhängig mit \(X_i\sim \mathrm{Bern}(\theta)\).

Für die beobachteten Daten gilt
\[
s_{\mathrm{obs}}=\sum_{i=1}^{10} x_i
=0+0+1+0+1+1+0+1+0+0=4.
\]

## i. Modell
\[
X_1,\dots,X_{10}\mid \theta \overset{\mathrm{i.i.d.}}{\sim}\mathrm{Bern}(\theta),
\qquad \theta\in(0,1),
\]
mit \(\theta=P(\text{Sechs})\) und \(P(1)=\cdots=P(5)=\frac{1-\theta}{5}\).

## ii. Nullhypothese
\[
H_0:\ \theta=\theta_0=\frac16
\]
(der Würfel ist fair).

## iii. Alternativhypothese
Wegen der Vermutung, dass der Würfel eher auf der Sechs landet,
\[
H_1:\ \theta>\frac16.
\]

## iv. Teststatistik
Für \(s=\sum_{i=1}^{10}x_i\) gilt
\[
L(\theta)=P_\theta(X_1=x_1,\dots,X_{10}=x_{10})
=\theta^s\left(\frac{1-\theta}{5}\right)^{10-s}.
\]
Der Likelihood-Quotient für ein \(\theta_A>\frac16\) ist
\[
R=\frac{L(\theta_0)}{L(\theta_A)}
=\left(\frac{\theta_0}{\theta_A}\right)^s
\left(\frac{1-\theta_0}{1-\theta_A}\right)^{10-s}.
\]
Für \(\theta_A>\theta_0\) ist \(R\) streng monoton fallend in \(s\). Kleine Werte von \(R\) entsprechen also großen Werten von \(s\). Daher ist
\[
T:=S:=\sum_{i=1}^{10}X_i
\]
eine äquivalente Teststatistik. Ich verwende im Folgenden \(T=S\).

## v. Verteilung der Teststatistik unter \(H_0\)
Unter \(H_0\) gilt \(\theta=\frac16\), also
\[
S\sim \mathrm{Bin}\left(10,\frac16\right),
\]
d.h.
\[
P_{H_0}(S=k)=\binom{10}{k}\left(\frac16\right)^k
\left(\frac56\right)^{10-k},\qquad k=0,\dots,10.
\]

## vi. Verwerfungsbereich
Wir suchen den kleinsten Wert \(k\), sodass
\[
P_{H_0}(S\ge k)\le \alpha=0.01.
\]
Mit Tabelle 1:
\[
P_{H_0}(S\ge 5)=1-P_{H_0}(S\le4)
=1-0.984=0.016>0.01,
\]
aber
\[
P_{H_0}(S\ge 6)=1-P_{H_0}(S\le5)
=1-0.997=0.003\le0.01.
\]
Daher ist der Verwerfungsbereich
\[
V=\{S\ge6\}=\{6,7,8,9,10\}.
\]
Äquivalent könnte man mit dem Likelihood-Quotienten \(R\) den Bereich
\(R\le c\) für ein passendes \(c\) verwenden; wegen der Monotonie entspricht dies genau \(S\ge6\).

## vii. Beobachteter Wert der Teststatistik
\[
s_{\mathrm{obs}}=4.
\]
Also
\[
T_{\mathrm{obs}}=4.
\]
Der zugehörige \(p\)-Wert wäre
\[
P_{H_0}(S\ge4)=1-P_{H_0}(S\le3)
=1-0.930=0.070>0.01.
\]
Falls man den generalisierten Likelihood-Quotienten selbst notiert: unter \(H_1\) ist
\(\hat\theta_{H_1}=s_{\mathrm{obs}}/10=0.4\), und
\[
R_{\mathrm{obs}}
=\frac{L(1/6)}{L(0.4)}
=
\left(\frac{1/6}{0.4}\right)^4
\left(\frac{5/6}{0.6}\right)^6
\approx 0.216.
\]
Dies ist nicht im Verwerfungsbereich.

## viii. Testentscheid
Da
\[
s_{\mathrm{obs}}=4<6,
\]
liegt der beobachtete Wert nicht im Verwerfungsbereich. Also wird \(H_0\) auf dem Signifikanzniveau \(\alpha=1\%\) nicht verworfen.

Es gibt somit auf dem \(1\%\)-Niveau keinen signifikanten Hinweis darauf, dass der Würfel zugunsten der Sechs gezinkt ist.
