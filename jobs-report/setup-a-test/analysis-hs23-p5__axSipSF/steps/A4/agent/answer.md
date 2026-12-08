Die Differentialgleichung
\[
y'(x)+y(x)=x^3
\]
ist linear. Ein integrierender Faktor ist \(\mu(x)=e^x\). Damit gilt
\[
(e^x y)'=e^x y'+e^x y=e^x(y'+y)=e^x x^3.
\]
Also folgt
\[
e^x y(x)=\int e^x x^3\,dx.
\]
Partielle Integration liefert
\[
\int e^x x^3\,dx=e^x\bigl(x^3-3x^2+6x-6\bigr).
\]
Somit ist
\[
e^x y(x)=e^x\bigl(x^3-3x^2+6x-6\bigr)+C
\]
für eine Konstante \(C\in\mathbb R\), also
\[
y(x)=x^3-3x^2+6x-6+C e^{-x}.
\]

Nun verwenden wir die Anfangsbedingung \(y(1)=1\). Es gilt
\[
y(1)=1-3+6-6+C e^{-1}
=-2+C e^{-1}.
\]
Die Bedingung \(y(1)=1\) ergibt daher
\[
-2+C e^{-1}=1
\quad\Longleftrightarrow\quad
C e^{-1}=3
\quad\Longleftrightarrow\quad
C=3e.
\]
Damit ist die Lösung des Anfangswertproblems
\[
\boxed{
y(x)=x^3-3x^2+6x-6+3e^{1-x},
\qquad x>0.
}
\]
Probe:
\[
y'(x)=3x^2-6x+6-3e^{1-x},
\]
also
\[
y'(x)+y(x)
= \bigl(3x^2-6x+6-3e^{1-x}\bigr)
+\bigl(x^3-3x^2+6x-6+3e^{1-x}\bigr)
=x^3,
\]
und
\[
y(1)=1-3+6-6+3e^{0}=1.
\]
Die angegebene Funktion ist somit die gesuchte Lösung.
