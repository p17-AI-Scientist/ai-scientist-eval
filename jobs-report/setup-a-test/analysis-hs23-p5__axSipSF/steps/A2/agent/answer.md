Aus A1 kennen wir alle Lösungen:
\[
y(x)=
\begin{cases}
C\exp\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \alpha\neq -1,\\[1.2ex]
\dfrac{C}{x}, & \alpha=-1,
\end{cases}
\qquad C\in\mathbb R.
\]
Eine nicht-triviale Lösung entspricht \(C\neq 0\).

### 1. Fall: \(\alpha>-1\)

Setze \(\beta=\alpha+1>0\). Dann ist
\[
|y(x)|=|C|\exp\left(-\frac{x^\beta}{\beta}\right).
\]
Für \(x>0\) gilt \(x^\beta\ge 0\) und \(\beta>0\), also
\[
-\frac{x^\beta}{\beta}\le 0.
\]
Damit folgt
\[
|y(x)|\le |C|
\]
für alle \(x>0\). Also ist jede Lösung beschränkt, und für \(C\neq 0\) ist eine beschränkte nicht-triviale Lösung vorhanden.

### 2. Fall: \(\alpha<-1\)

Dann ist \(\beta=\alpha+1<0\), also \(-\beta>0\). Für \(x\to 0^+\) gilt
\[
-\frac{x^\beta}{\beta}
= \frac{x^{-(-\beta)}}{-\beta}
\longrightarrow +\infty.
\]
Daher gilt für \(C\neq 0\)
\[
|y(x)|=|C|\exp\left(-\frac{x^\beta}{\beta}\right)\longrightarrow +\infty
\qquad (x\to 0^+).
\]
Somit ist keine nicht-triviale Lösung beschränkt.

### 3. Fall: \(\alpha=-1\)

Hier ist
\[
y(x)=\frac{C}{x}.
\]
Für \(C\neq 0\) gilt \(|y(x)|\to\infty\) für \(x\to 0^+\). Also ist keine nicht-triviale Lösung beschränkt.

Damit existiert genau dann eine beschränkte nicht-triviale Lösung auf \((0,\infty)\), wenn
\[
\boxed{\alpha>-1.}
\]
