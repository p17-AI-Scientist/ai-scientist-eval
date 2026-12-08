Die Differentialgleichung
\[
y'(x)+y(x)=x^3,\qquad x\in(0,\infty),
\]
ist linear erster Ordnung. Ein integrierender Faktor ist \(\mu(x)=e^x\), denn
\[
(e^x y(x))'=e^x\bigl(y'(x)+y(x)\bigr)=e^x x^3.
\]
Also gilt
\[
e^x y(x)=\int x^3 e^x\,dx.
\]
Nun ist
\[
\int x^3e^x\,dx=e^x\bigl(x^3-3x^2+6x-6\bigr),
\]
denn die Ableitung von \(e^x(x^3-3x^2+6x-6)\) ist
\[
e^x(x^3-3x^2+6x-6)+e^x(3x^2-6x+6)=e^x x^3.
\]
Damit erhalten wir die allgemeine Lösung
\[
y(x)=x^3-3x^2+6x-6+C e^{-x},
\qquad C\in\mathbb R.
\]
Die Anfangsbedingung \(y(1)=1\) liefert
\[
1=1-3+6-6+C e^{-1}=-2+C e^{-1}.
\]
Also ist
\[
C e^{-1}=3,
\qquad\text{also}\qquad C=3e.
\]
Somit lautet die Lösung des Anfangswertproblems
\[
\boxed{
y(x)=x^3-3x^2+6x-6+3e^{1-x},
\qquad x\in(0,\infty).
}
\]
