Für eine nicht-triviale Lösung ist \(C\neq 0\). Nach A1 gilt:

- Für \(\alpha=-1\):
  \[
  y(x)=\frac{C}{x}.
  \]
  Für \(C\neq 0\) gilt \(\left|\frac{C}{x}\right|\to\infty\) für \(x\to 0^+\). Also ist die Lösung unbeschränkt. \(\alpha=-1\) scheidet aus.

- Für \(\alpha\neq -1\):
  \[
  y(x)=C\exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).
  \]

  **Fall \(\alpha>-1\):** Dann ist \(\alpha+1>0\), und für \(x>0\) gilt
  \[
  \frac{x^{\alpha+1}}{\alpha+1}\ge 0,
  \]
  also
  \[
  0< \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right)\le 1.
  \]
  Damit ist \(y\) für jedes \(C\in\mathbb R\) beschränkt. Insbesondere gibt es für \(C\neq 0\) eine beschränkte nicht-triviale Lösung. Also sind alle \(\alpha>-1\) zulässig.

  **Fall \(\alpha<-1\):** Setze \(\gamma=-(\alpha+1)>0\). Dann ist
  \[
  y(x)=C\exp\left(\frac{x^{-(\alpha+1)}}{\gamma}\right)
  =C\exp\left(\frac{1}{\gamma x^\gamma}\right).
  \]
  Für \(C\neq 0\) gilt
  \[
  \left|y(x)\right|\to\infty
  \]
  für \(x\to 0^+\), denn \(\frac{1}{\gamma x^\gamma}\to\infty\). Die Lösung ist also unbeschränkt. \(\alpha<-1\) scheidet aus.

Somit existiert genau dann eine beschränkte nicht-triviale Lösung auf \((0,\infty)\), wenn
\[
\boxed{\alpha>-1}
\]
gilt.
