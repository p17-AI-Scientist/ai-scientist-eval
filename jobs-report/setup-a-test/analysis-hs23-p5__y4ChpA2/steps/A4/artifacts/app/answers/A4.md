Für \(x>0\) ist die Differentialgleichung
\[
y'(x)+y(x)=x^3
\]
linear. Ein integrierender Faktor ist
\[
\mu(x)=e^x.
\]
Damit gilt
\[
(e^x y(x))'=e^x\bigl(y'(x)+y(x)\bigr)=x^3e^x.
\]
Also ist
\[
e^x y(x)=\int x^3e^x\,dx.
\]
Partielle Integration liefert
\[
\int x^3e^x\,dx=e^x\bigl(x^3-3x^2+6x-6\bigr).
\]
Somit gilt für die allgemeine Lösung
\[
y(x)=x^3-3x^2+6x-6+Ce^{-x},\qquad C\in\mathbb R.
\]

Nun wird die Anfangsbedingung \(y(1)=1\) verwendet. Einsetzen ergibt
\[
1=y(1)=1-3+6-6+Ce^{-1}=-2+\frac{C}{e}.
\]
Daraus folgt
\[
\frac{C}{e}=3,
\]
also
\[
C=3e.
\]
Damit ist die Lösung des Anfangswertproblems
\[
\boxed{y(x)=x^3-3x^2+6x-6+3e^{1-x}}.
\]
Durch Einsetzen überzeugt man sich, dass diese Funktion die Differentialgleichung auf \((0,\infty)\) löst und \(y(1)=1\) erfüllt. Wegen der Eindeutigkeit der Lösung einer linearen Differentialgleichung erster Ordnung mit stetigem Koeffizienten ist dies die eindeutige Lösung.
