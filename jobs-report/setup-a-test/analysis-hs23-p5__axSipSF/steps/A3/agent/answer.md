Für \(x>0\) ist die Gleichung
\[
y'(x)+\frac1x y(x)=\sin x
\]
linear. Ein integrierender Faktor ist \(\mu(x)=x\). Damit gilt
\[
(xy)'=x y'+y=x\left(y'+\frac1x y\right)=x\sin x.
\]
Also folgt
\[
xy(x)=\int x\sin x\,dx.
\]
Partielle Integration liefert
\[
\int x\sin x\,dx=-x\cos x+\sin x.
\]
Somit ist
\[
xy(x)=-x\cos x+\sin x+C
\]
für eine Konstante \(C\in\mathbb R\). Division durch \(x>0\) ergibt alle Lösungen
\[
\boxed{
y(x)=-\cos x+\frac{\sin x}{x}+\frac{C}{x},
\qquad x>0,\quad C\in\mathbb R.
}
\]

### Beschränktheit

Wir untersuchen die einzelnen Terme für \(x>0\).

- Der Term \(-\cos x\) ist beschränkt, denn \(|-\cos x|\le 1\).
- Für \(\frac{\sin x}{x}\) gilt
  \[
  \left|\frac{\sin x}{x}\right|\le \frac1x\le 1
  \qquad (x\ge 1),
  \]
  und für \(0<x<1\) ist die Funktion stetig mit Grenzwert \(1\) für \(x\to 0^+\). Also ist \(\frac{\sin x}{x}\) auf \((0,\infty)\) beschränkt.
- Der Term \(\frac{C}{x}\) ist genau dann beschränkt, wenn \(C=0\). Ist nämlich \(C\neq 0\), so gilt
  \[
  \left|\frac{C}{x}\right|\to\infty
  \qquad (x\to 0^+).
  \]
  Für \(C=0\) verschwindet dieser Term.

Daher ist eine Lösung genau dann auf \((0,\infty)\) beschränkt, wenn \(C=0\). Die einzige beschränkte Lösung ist also
\[
\boxed{
y(x)=-\cos x+\frac{\sin x}{x},
\qquad x>0.
}
\]

Alle anderen Lösungen mit \(C\neq 0\) sind wegen des Terms \(\frac{C}{x}\) für \(x\to 0^+\) unbeschränkt.
