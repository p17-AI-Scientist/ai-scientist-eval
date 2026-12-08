Das dritte Taylorpolynom von \(f\) bei \((0,0)\) ist

\[
T_3 f(x,y)=1+x+\frac12 x^2+y^2+xy^2.
\]

Begründung: Sei
\[
u(x,y)=\sin x+y^2.
\]
Dann ist \(f(x,y)=e^{u(x,y)}\). Mit
\[
\sin x=x-\frac{x^3}{6}+O(x^5)
\]
und \(r=\sqrt{x^2+y^2}\) gilt
\[
u=x+y^2-\frac{x^3}{6}+O(r^5).
\]
Für die Exponentialfunktion verwenden wir
\[
e^u=1+u+\frac{u^2}{2}+\frac{u^3}{6}+O(u^4).
\]
Modulo Terme der Ordnung \(O(r^4)\) berechnen wir
\[
u^2=\left(x+y^2-\frac{x^3}{6}+O(r^5)\right)^2
=x^2+2xy^2+O(r^4),
\]
denn \(y^4\) und \(x^4\) sind bereits von vierter Ordnung. Ferner ist
\[
u^3=x^3+O(r^4),
\]
weil alle weiteren Terme mindestens vierte Ordnung haben. Damit folgt
\[
\begin{aligned}
e^u
&=1+\left(x+y^2-\frac{x^3}{6}\right)
+\frac12\left(x^2+2xy^2\right)
+\frac16x^3+O(r^4)\\
&=1+x+\frac12x^2+y^2+xy^2+O(r^4),
\end{aligned}
\]
da sich die Terme \(-\frac{x^3}{6}\) und \(+\frac{x^3}{6}\) gegenseitig aufheben. Da ein Polynom \(T_3\) mit
\[
f(x,y)=T_3(x,y)+O(r^4)
\]
genau das Taylorpolynom dritten Grades ist, folgt
\[
\boxed{T_3f(x,y)=1+x+\frac12x^2+y^2+xy^2}.
\]
