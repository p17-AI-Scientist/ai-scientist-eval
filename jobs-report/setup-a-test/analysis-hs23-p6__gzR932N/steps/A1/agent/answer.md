```markdown
Sei
\[
u(x,y)=\sin(x)+y^2.
\]
Mit der Reihenentwicklung
\[
\sin x=x-\frac{x^3}{6}+O(x^5)
\]
gilt modulo Terme totaler Ordnung \(\ge 4\):
\[
u=x+y^2-\frac{x^3}{6}+O(x^5).
\]
Für die Exponentialfunktion gilt
\[
e^u=1+u+\frac{u^2}{2}+\frac{u^3}{6}+O(\|(x,y)\|^4).
\]
Nun berechnen wir die benötigten Potenzen von \(u\) bis zur totalen Ordnung \(3\):
\[
u^2=(x+y^2+O(\|(x,y)\|^3))^2
\equiv x^2+2xy^2 \pmod{\|(x,y)\|^4},
\]
und
\[
u^3=(x+y^2+O(\|(x,y)\|^3))^3
\equiv x^3 \pmod{\|(x,y)\|^4}.
\]
Damit folgt
\[
\begin{aligned}
e^{\sin x+y^2}
&=1+\left(x+y^2-\frac{x^3}{6}\right)
+\frac12\left(x^2+2xy^2\right)
+\frac16x^3
+O(\|(x,y)\|^4)\\
&=1+x+\frac12x^2+y^2+xy^2
+\left(-\frac16x^3+\frac16x^3\right)
+O(\|(x,y)\|^4)\\
&=1+x+\frac12x^2+y^2+xy^2
+O(\|(x,y)\|^4).
\end{aligned}
\]
Das dritte Taylorpolynom von \(f\) bei \((0,0)\) ist daher
\[
\boxed{T_3f(x,y)=1+x+\frac12x^2+y^2+xy^2.}
\]
```
