**Jacobimatrix von** \(f\)

Die gegebene Funktion ist  

\[
f:\mathbb{R}^{2}\to\mathbb{R},\qquad 
f(x,y)=e^{\sin x + y^{2}} .
\]

Um die Jacobimatrix zu bestimmen, berechnen wir die partiellen Ableitungen von \(f\) nach \(x\) bzw. \(y\).

---

### Ableitung nach \(x\)

\[
\frac{\partial f}{\partial x}(x,y)=
\frac{d}{dx}\Bigl(e^{\sin x + y^{2}}\Bigr)
= e^{\sin x + y^{2}}\;\frac{d}{dx}(\sin x + y^{2})
= e^{\sin x + y^{2}}\;\cos x .
\]

Hier wurde die Kettenregel benutzt; \(\frac{d}{dx}\sin x=\cos x\) und \(y^{2}\) ist konstant bezüglich \(x\).

---

### Ableitung nach \(y\)

\[
\frac{\partial f}{\partial y}(x,y)=
\frac{d}{dy}\Bigl(e^{\sin x + y^{2}}\Bigr)
= e^{\sin x + y^{2}}\;\frac{d}{dy}(\sin x + y^{2})
= e^{\sin x + y^{2}}\;(2y) .
\]

Auch hier kommt die Kettenregel zum Tragen; \(\frac{d}{dy}y^{2}=2y\) und \(\sin x\) ist konstant bezüglich \(y\).

---

### Jacobimatrix

Für eine skalare Zielgröße ist die Jacobimatrix gleich dem Gradienten und wird gewöhnlich als Zeilenvektor geschrieben:

\[
J_f(x,y)=\begin{bmatrix}
\displaystyle\frac{\partial f}{\partial x}(x,y) &
\displaystyle\frac{\partial f}{\partial y}(x,y)
\end{bmatrix}
=
\begin{bmatrix}
e^{\sin x + y^{2}}\cos x \;,\;
2y\,e^{\sin x + y^{2}}
\end{bmatrix}.
\]

Alternativ kann man die Jacobimatrix als Spaltenvektor auffassen:

\[
J_f(x,y)=
\begin{pmatrix}
e^{\sin x + y^{2}}\cos x \\[4pt]
2y\,e^{\sin x + y^{2}}
\end{pmatrix}.
\]

Damit ist die Jacobimatrix von \(f\) für beliebige \((x,y)\in\mathbb{R}^{2}\) vollständig bestimmt.
