Die Funktionen \(\sin:\mathbb{R}\to\mathbb{R}\) und \(\cos:\mathbb{R}\to\mathbb{R}\) sind beliebig oft differenzierbar, also \(C^\infty\). Die Projektionen
\[
\pi_1,\pi_2:(-3,3)\times(-3,3)\to\mathbb{R},\qquad 
\pi_1(x,y)=x,\quad \pi_2(x,y)=y,
\]
sind ebenfalls \(C^\infty\). Somit ist
\[
f(x,y)=\sin(x)\cos(y)=\bigl(\sin\circ \pi_1\bigr)(x,y)\cdot \bigl(\cos\circ \pi_2\bigr)(x,y)
\]
als Produkt und Verkettung von \(C^\infty\)-Funktionen wieder \(C^\infty\).

Alternativ sieht man dies direkt über die partiellen Ableitungen: Für alle \(m,n\in\mathbb{N}_0\) gilt
\[
\partial_x^m\partial_y^n f(x,y)
=
\left(\frac{d^m}{dx^m}\sin x\right)
\left(\frac{d^n}{dy^n}\cos y\right),
\]
und die Ableitungen von \(\sin\) und \(\cos\) sind wieder \(\pm\sin\) bzw. \(\pm\cos\). Daher existieren alle partiellen Ableitungen beliebiger Ordnung und sind stetig. Folglich ist \(f\in C^\infty\bigl((-3,3)\times(-3,3)\bigr)\).
