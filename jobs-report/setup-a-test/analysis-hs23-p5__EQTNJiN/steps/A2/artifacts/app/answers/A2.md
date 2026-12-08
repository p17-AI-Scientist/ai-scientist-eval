Nach A1 sind alle Lösungen auf \((0,\infty)\) gegeben durch
\[
y(x)=
\begin{cases}
C\exp\!\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \alpha\neq -1,\\[1.2ex]
\dfrac{C}{x}, & \alpha=-1,
\end{cases}
\qquad C\in\mathbb R.
\]

Wir suchen eine nicht-triviale beschränkte Lösung, also \(C\neq 0\).

### Fall \(\alpha=-1\)

Dann ist
\[
y(x)=\frac{C}{x}.
\]
Für \(C\neq 0\) gilt
\[
|y(x)|\to \infty \quad \text{für } x\downarrow 0.
\]
Also gibt es keine nicht-triviale beschränkte Lösung für \(\alpha=-1\).

### Fall \(\alpha\neq -1\)

Für \(C\neq 0\) ist
\[
|y(x)|=|C|\exp\!\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).
\]
Die Exponentialfunktion ist genau dann auf \((0,\infty)\) beschränkt, wenn der Exponent
\[
-\frac{x^{\alpha+1}}{\alpha+1}
\]
nach oben beschränkt ist.

- Ist \(\alpha+1>0\), also \(\alpha>-1\), so gilt für \(x>0\)
  \[
  \frac{x^{\alpha+1}}{\alpha+1}\ge 0
  \]
  und daher
  \[
  -\frac{x^{\alpha+1}}{\alpha+1}\le 0.
  \]
  Somit ist
  \[
  |y(x)|\le |C|
  \]
  für alle \(x>0\). Also liefern alle \(C\neq 0\) beschränkte nicht-triviale Lösungen.

- Ist \(\alpha+1<0\), also \(\alpha<-1\), so gilt für \(x\downarrow 0\)
  \[
  x^{\alpha+1}\to \infty.
  \]
  Wegen \(\alpha+1<0\) folgt
  \[
  -\frac{x^{\alpha+1}}{\alpha+1}\to +\infty.
  \]
  Daher ist \(|y(x)|\) unbeschränkt auf \((0,\infty)\). Es gibt also keine nicht-triviale beschränkte Lösung.

Somit existiert genau dann eine beschränkte nicht-triviale Lösung, wenn
\[
\boxed{\alpha>-1}
\]
gilt.
