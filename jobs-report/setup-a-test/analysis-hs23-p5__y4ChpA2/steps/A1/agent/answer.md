Für \(x>0\) ist \(x^\alpha\) stetig. Wir schreiben die Differentialgleichung als
\[
y'(x)+x^\alpha y(x)=0.
\]
Mit dem integrierenden Faktor
\[
\mu(x)=\exp\left(\int x^\alpha\,dx\right)
\]
gilt
\[
\bigl(\mu(x)y(x)\bigr)'=\mu(x)\bigl(y'(x)+x^\alpha y(x)\bigr)=0.
\]
Also ist \(\mu(x)y(x)\) auf dem Intervall \((0,\infty)\) konstant, d. h.
\[
y(x)=C\exp\left(-\int x^\alpha\,dx\right)
\]
für ein \(C\in\mathbb R\).

Nun unterscheiden wir zwei Fälle:

1. **Fall \(\alpha\neq -1\):**
\[
\int x^\alpha\,dx=\frac{x^{\alpha+1}}{\alpha+1}.
\]
Damit sind alle Lösungen
\[
\boxed{y(x)=C\exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right),\qquad C\in\mathbb R.}
\]

2. **Fall \(\alpha=-1\):**
\[
\int x^{-1}\,dx=\ln x.
\]
Damit sind alle Lösungen
\[
\boxed{y(x)=C\exp(-\ln x)=\frac{C}{x},\qquad C\in\mathbb R.}
\]

In beiden Fällen ist \(C\in\mathbb R\) beliebig, und durch Einsetzen prüft man direkt nach, dass diese Funktionen die Differentialgleichung auf \((0,\infty)\) lösen. Wegen der eindeutigen Lösbarkeit linearer Differentialgleichungen erster Ordnung mit stetigem Koeffizienten sind dies bereits alle reellwertigen Lösungen.
