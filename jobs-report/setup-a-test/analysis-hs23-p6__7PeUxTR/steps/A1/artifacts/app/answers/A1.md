Das dritte Taylorpolynom von \(f\) bei \((0,0)\) ist

\[
T_3(x,y)=1+x+\frac{x^2}{2}+y^2+xy^2.
\]

Begründung:  
Mit \(u=\sin x+y^2\) gilt \(f(x,y)=e^u\). Wir entwickeln bis zu Termen vom Gesamtgrad \(3\). Es ist

\[
\sin x=x-\frac{x^3}{6}+O(x^5),
\]

also

\[
u=x+y^2-\frac{x^3}{6}+O(x^5).
\]

Ferner gilt

\[
e^u=1+u+\frac{u^2}{2}+\frac{u^3}{6}+O(\|u\|^4).
\]

Bis zum Gesamtgrad \(3\) ergibt sich

\[
u=x+y^2-\frac{x^3}{6}+\cdots,
\]

\[
\frac{u^2}{2}
=\frac{x^2}{2}+xy^2+\cdots,
\]

und

\[
\frac{u^3}{6}
=\frac{x^3}{6}+\cdots.
\]

Damit folgt

\[
e^{\sin x+y^2}
=1+\left(x+y^2-\frac{x^3}{6}\right)
+\left(\frac{x^2}{2}+xy^2\right)
+\frac{x^3}{6}
+\text{Terme vom Grad }\ge 4.
\]

Die \(x^3\)-Terme heben sich auf, und man erhält

\[
f(x,y)=1+x+\frac{x^2}{2}+y^2+xy^2
+O\bigl((x^2+y^2)^2\bigr).
\]

Daher ist das gesuchte Taylorpolynom dritten Grades

\[
\boxed{T_3(x,y)=1+x+\frac{x^2}{2}+y^2+xy^2.}
\]
