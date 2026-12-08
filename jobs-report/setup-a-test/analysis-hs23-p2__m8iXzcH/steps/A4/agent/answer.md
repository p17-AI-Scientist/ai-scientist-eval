Für \(x\ge 0\) ist die Bedingung \(xy\le 1\) äquivalent zu
\[
y\le \frac1x \quad (x>0),
\]
während für \(x=0\) alle \(y\in[-e,e]\) zulässig sind.

Für \(0\le x\le \frac1e\) gilt \(\frac1x\ge e\), also ist der gesamte vertikale Abschnitt \([-e,e]\) in \(A\cap B\) enthalten. Für \(\frac1e<x\le e\) ist der zulässige \(y\)-Bereich dagegen
\[
-e\le y\le \frac1x.
\]
Damit ist der Flächeninhalt
\[
\begin{aligned}
|A\cap B|
&=\int_0^{1/e} 2e\,dx
+\int_{1/e}^{e}\left(e+\frac1x\right)\,dx\\
&=2e\cdot\frac1e
+\left[e x+\ln x\right]_{1/e}^{e}\\
&=2+\left(e^2-1\right)+2\\
&=e^2+3.
\end{aligned}
\]
Also ist der gesuchte Flächeninhalt
\[
\boxed{e^2+3}.
\]

Da \(e>1\), ist \(\frac1e<e\), sodass die verwendete Zerlegung des Integrationsbereichs zulässig ist.
