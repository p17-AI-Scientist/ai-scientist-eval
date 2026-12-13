**Problem 6 – A3 (2 Punkte)**  

Der Graph von  

\[
f(x,y)=e^{\sin x + y^{2}},\qquad (x,y)\in\mathbb R^{2},
\]

ist die Fläche  

\[
S=\{\, (x,y,z)\in\mathbb R^{3}\mid z = f(x,y)\,\}.
\]

Für einen Punkt \((x_{0},y_{0})\) ist die Tangentialebene an \(S\) durch  

\[
z = f(x_{0},y_{0}) 
      + f_{x}(x_{0},y_{0})(x-x_{0})
      + f_{y}(x_{0},y_{0})(y-y_{0}),
\]

wobei  

\[
f_{x}=\partial_{x}f,\qquad f_{y}=\partial_{y}f .
\]

Eine Ebene ist **horizontal**, wenn ihr Normalenvektor senkrecht zur \(z\)-Achse ist, d. h. wenn die Ebene die Form  

\[
z = \text{konstant}
\]

hat.  Das passiert genau dann, wenn die Koeffizienten von \(x\) und \(y\) in obiger Gleichung verschwinden, also

\[
f_{x}(x_{0},y_{0})=0\quad\text{und}\quad f_{y}(x_{0},y_{0})=0 .
\]

---

### 1. Partielle Ableitungen (siehe Aufgabe A2)

\[
\begin{aligned}
f_{x}(x,y) &= e^{\sin x + y^{2}}\;\cos x,\\[2mm]
f_{y}(x,y) &= 2y\,e^{\sin x + y^{2}} .
\end{aligned}
\]

Die Exponentialfunktion ist niemals Null, also können die Gleichungen nur durch die Faktoren \(\cos x\) bzw. \(2y\) null werden.

---

### 2. Gleichungen für horizontale Tangentialebene

\[
\begin{cases}
e^{\sin x_{0}+y_{0}^{2}}\cos x_{0}=0,\\[2mm]
2y_{0}\,e^{\sin x_{0}+y_{0}^{2}}=0.
\end{cases}
\Longrightarrow
\begin{cases}
\cos x_{0}=0,\\[2mm]
y_{0}=0.
\end{cases}
\]

---

### 3. Lösung für \((x_{0},y_{0})\)

\[
\cos x_{0}=0 \;\Longrightarrow\; x_{0}= \frac{\pi}{2}+k\pi,\qquad k\in\mathbb Z,
\]
und gleichzeitig \(y_{0}=0\).

Damit lautet die Menge aller Punkte, an denen die Tangentialebene horizontal ist:

\[
\boxed{\; \bigl\{\,(\tfrac{\pi}{2}+k\pi,\;0)\mid k\in\mathbb Z \bigr\}\; } .
\]

Für jedes solcher Punkte ist die Tangentialebene schlicht die Ebene  

\[
z = f\!\left(\tfrac{\pi}{2}+k\pi,0\right)
   = e^{\sin\left(\tfrac{\pi}{2}+k\pi\right)} 
   = e^{(-1)^{k}} \;(=e\ \text{oder}\ e^{-1}),
\]

also eine horizontale Ebene. ∎
