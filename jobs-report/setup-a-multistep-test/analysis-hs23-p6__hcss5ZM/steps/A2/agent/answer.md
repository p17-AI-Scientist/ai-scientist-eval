**Problem 6 – A2 (1 Punkt)**  

Die gegebene Funktion ist  

\[
f:\mathbb{R}^{2}\to\mathbb{R},\qquad f(x,y)=e^{\sin x + y^{2}} .
\]

Da \(f\) reell‑wertig ist, besteht die Jacobi‑Matrix aus einer einzigen Zeile, also aus dem Gradienten von \(f\):
\[
J_{f}(x,y)=\bigl[\partial_{x}f(x,y),\;\partial_{y}f(x,y)\bigr].
\]

---

### Ableitung nach \(x\)

\[
\partial_{x}f(x,y)
   =\frac{\partial}{\partial x}\Bigl(e^{\sin x + y^{2}}\Bigr)
   =e^{\sin x + y^{2}}\;\frac{\partial}{\partial x}(\sin x + y^{2})
   =e^{\sin x + y^{2}}\;\cos x .
\]

Hier haben wir die Kettenregel benutzt und die Tatsache ausgenutzt, dass \(y^{2}\) konstant bezüglich \(x\) ist.

### Ableitung nach \(y\)

\[
\partial_{y}f(x,y)
   =\frac{\partial}{\partial y}\Bigl(e^{\sin x + y^{2}}\Bigr)
   =e^{\sin x + y^{2}}\;\frac{\partial}{\partial y}(\sin x + y^{2})
   =e^{\sin x + y^{2}}\;(2y)
   =2y\,e^{\sin x + y^{2}} .
\]

Auch hier erfolgt die Anwendung der Kettenregel; \(\sin x\) ist konstant bezüglich \(y\).

---

## Ergebnis

\[
\boxed{\,J_{f}(x,y)=\bigl[\,e^{\sin x + y^{2}}\cos x\;,\; 2y\,e^{\sin x + y^{2}}\,\bigr]\,}.
\]

Damit ist die Jacobi‑Matrix von \(f\) für jedes \((x,y)\in\mathbb{R}^{2}\) bestimmt. ∎
