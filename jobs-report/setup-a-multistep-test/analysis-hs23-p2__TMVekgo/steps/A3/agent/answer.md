**A3 – Maximales \(f(x,y)=x+y\) auf der Ellipse \(\displaystyle x^{2}+\frac13 y^{2}=1\)**  

---

### 1.  Zielfunktion und Nebenbedingung  

\[
\begin{cases}
\displaystyle f(x,y)=x+y ,\\[4pt]
g(x,y)=x^{2}+\frac13 y^{2}-1=0 .
\end{cases}
\]

Da die Menge \(\{(x,y)\mid g(x,y)=0\}\) kompakt (abgeschlossene Ellipse) ist, besitzt \(f\) dort ein Maximum und ein Minimum.

---

### 2.  Lagrange‑Multiplikatoren  

Wir suchen \((x,y,\lambda)\) mit  

\[
\nabla f(x,y)=\lambda\,\nabla g(x,y), \qquad g(x,y)=0 .
\]

\[
\nabla f=(1,\,1),\qquad 
\nabla g=\bigl(2x,\;\tfrac{2}{3}y\bigr).
\]

Damit erhalten wir das Gleichungssystem  

\[
\begin{cases}
1 = \lambda \, 2x,\\[4pt]
1 = \lambda \,\dfrac{2}{3}y,\\[4pt]
x^{2}+\dfrac13 y^{2}=1 .
\end{cases}
\]

Aus den ersten beiden Gleichungen  

\[
\lambda=\frac{1}{2x}=\frac{3}{2y}\quad\Longrightarrow\quad y=3x .
\]

---

### 3.  Einsetzen in die Nebenbedingung  

\[
x^{2}+\frac13(3x)^{2}=x^{2}+3x^{2}=4x^{2}=1
\;\Longrightarrow\;
x^{2}=\frac14 .
\]

\[
\boxed{x=\pm\frac12},\qquad y=3x=\boxed{\pm\frac32}.
\]

---

### 4.  Funktionswerte  

\[
f\bigl(\tfrac12,\tfrac32\bigr)=\tfrac12+\tfrac32=2,
\qquad
f\bigl(-\tfrac12,-\tfrac32\bigr)=-2 .
\]

Da die Ellipse nur die beiden kritischen Punkte liefert und das Maximum eindeutig größer ist als das Minimum, gilt:

\[
\boxed{\displaystyle \max_{\,x^{2}+\frac13y^{2}=1}\;(x+y)=2 } ,
\]

erreicht im Punkt  

\[
\boxed{(x,y)=\Bigl(\tfrac12,\;\tfrac32\Bigr)} .
\]

Das zugehörige Minimum ist \(-2\) und wird im Punkt \(\bigl(-\frac12,-\frac32\bigr)\) realisiert. 

---  

**Ergebnis:** Der größte mögliche Wert von \(x+y\) auf der gegebenen Ellipse beträgt **2**, erreicht bei \((\tfrac12,\tfrac32)\).
