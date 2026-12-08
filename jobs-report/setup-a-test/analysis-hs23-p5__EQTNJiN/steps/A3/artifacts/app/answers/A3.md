Die Gleichung
\[
y'(x)+\frac1x y(x)=\sin x,\qquad x\in(0,\infty),
\]
ist linear. Für \(x>0\) ist
\[
\mu(x)=x
\]
ein integrierender Faktor, denn
\[
\mu(x)\left(y'(x)+\frac1x y(x)\right)=xy'(x)+y(x)=(xy(x))'.
\]
Daher gilt
\[
(xy(x))'=x\sin x.
\]
Nun ist
\[
\int x\sin x\,dx=-x\cos x+\sin x,
\]
denn die Ableitung der rechten Seite ist
\[
-\cos x+x\sin x+\cos x=x\sin x.
\]
Also folgt
\[
xy(x)=-x\cos x+\sin x+C
\]
mit einer Konstanten \(C\in\mathbb R\). Somit sind alle Lösungen auf \((0,\infty)\)
\[
\boxed{
y(x)=-\cos x+\frac{\sin x}{x}+\frac{C}{x},
\qquad C\in\mathbb R.
}
\]

### Beschränktheit

Die Terme \(-\cos x\) und \(\frac{\sin x}{x}\) sind auf \((0,\infty)\) beschränkt: Es gilt \(|\cos x|\le 1\), und
\[
\left|\frac{\sin x}{x}\right|\le \frac1x \quad \text{für } x\ge 1,
\]
sowie
\[
\left|\frac{\sin x}{x}\right|\le 1 \quad \text{für } 0<x\le 1.
\]
Der Term \(\frac{C}{x}\) ist dagegen genau dann beschränkt, wenn \(C=0\) gilt; für \(C\neq 0\) gilt
\[
\left|\frac{C}{x}\right|\to\infty
\qquad \text{für } x\downarrow 0.
\]

Daher ist genau die Lösung
\[
\boxed{
y(x)=-\cos x+\frac{\sin x}{x}
}
\]
beschränkt. Alle anderen Lösungen sind unbeschränkt.
