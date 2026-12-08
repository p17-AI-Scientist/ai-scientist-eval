Für \(x\in(0,\infty)\) ist die Differentialgleichung
\[
y'(x)+x^\alpha y(x)=0
\]
linear und homogen mit stetigem Koeffizienten \(x^\alpha\). Wir unterscheiden zwei Fälle.

### Fall 1: \(\alpha\neq -1\)

Ein integrierender Faktor ist
\[
\mu(x)=\exp\left(\int x^\alpha\,dx\right)
=\exp\left(\frac{x^{\alpha+1}}{\alpha+1}\right).
\]
Dann gilt
\[
(\mu y)'=\mu y'+\mu x^\alpha y
=\mu\bigl(y'+x^\alpha y\bigr)=0.
\]
Also ist \(\mu y\) konstant, d. h. es gibt ein \(C\in\mathbb R\) mit
\[
y(x)=C\exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right),
\qquad x>0.
\]

### Fall 2: \(\alpha=-1\)

Dann lautet die Gleichung
\[
y'(x)+\frac1x y(x)=0.
\]
Mit dem integrierenden Faktor \(\mu(x)=x\) folgt
\[
(xy)'=x y'+y=x\left(y'+\frac1x y\right)=0.
\]
Daher ist \(xy\) konstant, also gibt es ein \(C\in\mathbb R\) mit
\[
y(x)=\frac{C}{x},\qquad x>0.
\]

Somit sind alle reellwertigen Lösungen auf \((0,\infty)\):
\[
\boxed{
y(x)=
\begin{cases}
\displaystyle C\exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right), & \alpha\neq -1,\\[1.2ex]
\displaystyle \frac{C}{x}, & \alpha=-1,
\end{cases}
\qquad C\in\mathbb R.
}
\]
Dabei ist \(C\) jeweils beliebig reell; insbesondere ist auch die Nulllösung enthalten.
