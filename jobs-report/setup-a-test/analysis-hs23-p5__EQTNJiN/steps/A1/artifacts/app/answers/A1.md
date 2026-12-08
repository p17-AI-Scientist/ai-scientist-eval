Für die Differentialgleichung
\[
y'(x)+x^\alpha y(x)=0,\qquad x\in(0,\infty),
\]
betrachten wir einen integrierenden Faktor.

### Fall 1: \(\alpha\neq -1\)

Dann ist
\[
\int x^\alpha\,dx=\frac{x^{\alpha+1}}{\alpha+1}.
\]
Setze
\[
\mu(x)=\exp\!\left(\frac{x^{\alpha+1}}{\alpha+1}\right)>0.
\]
Dann gilt
\[
(\mu(x)y(x))'
=\mu(x)\left(y'(x)+x^\alpha y(x)\right)=0.
\]
Also ist \(\mu(x)y(x)=C\) für eine Konstante \(C\in\mathbb R\), und daher
\[
y(x)=C\exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right),
\qquad C\in\mathbb R.
\]

### Fall 2: \(\alpha=-1\)

Dann lautet die Gleichung
\[
y'+\frac1x y=0.
\]
Für \(x>0\) ist ein integrierender Faktor \(\mu(x)=x\). Es folgt
\[
(xy(x))'=x\left(y'(x)+\frac1x y(x)\right)=0,
\]
also \(xy(x)=C\) mit \(C\in\mathbb R\). Somit
\[
y(x)=\frac{C}{x},\qquad C\in\mathbb R.
\]

### Gesamtlösung

Alle reellwertigen Lösungen auf \((0,\infty)\) sind daher
\[
\boxed{
y(x)=
\begin{cases}
C\exp\!\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \alpha\neq -1,\\[1.2ex]
C\dfrac1x, & \alpha=-1,
\end{cases}
\qquad C\in\mathbb R.
}
\]
Insbesondere ist für jedes \(\alpha\in\mathbb R\) auch die Nullfunktion enthalten, indem man \(C=0\) wählt.
