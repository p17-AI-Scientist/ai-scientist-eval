**Aufgabe A3 – Maximierung von \(f(x,y)=x+y\) auf der Ellipse**  

\[
E=\left\{(x,y)\in\mathbb R^{2}\;\middle|\;x^{2}+\frac13\,y^{2}=1\right\}.
\]

Da \(E\) kompakt ist und \(f\) stetig, besitzt \(f\) ein globales Maximum und Minimum auf \(E\). Wir bestimmen das Maximum mit den **Lagrangeschen Multiplikatoren**.

---

### 1.  Lagrange‑Gleichungen  

Setze  

\[
g(x,y)=x^{2}+\frac13\,y^{2}-1=0 .
\]

Gesucht sind \((x,y,\lambda)\) mit  

\[
\nabla f(x,y)=\lambda \,\nabla g(x,y).
\]

Das liefert das System  

\[
\begin{cases}
1 = \lambda \, 2x,\\[4pt]
1 = \lambda \,\dfrac{2}{3}y,\\[4pt]
x^{2}+\dfrac13\,y^{2}=1 .
\end{cases}
\tag{1}
\]

Aus den beiden ersten Gleichungen erhalten wir  

\[
\lambda = \frac{1}{2x}= \frac{3}{2y}\quad\Longrightarrow\quad \frac{1}{x}= \frac{3}{y}
\quad\Longrightarrow\quad y = 3x .
\tag{2}
\]

---

### 2.  Einsetzen in die Nebenbedingung  

Setze \(y=3x\) in \(x^{2}+\frac13y^{2}=1\):

\[
x^{2}+\frac13(3x)^{2}=x^{2}+3x^{2}=4x^{2}=1
\;\Longrightarrow\;
x^{2}= \frac14
\;\Longrightarrow\;
x=\pm\frac12 .
\]

Mit (2) folgt  

\[
y = 3x = \pm\frac32 .
\]

Damit erhalten wir die beiden kritischen Punkte auf der Ellipse  

\[
\Bigl(\tfrac12,\tfrac32\Bigr), \qquad 
\Bigl(-\tfrac12,-\tfrac32\Bigr).
\]

---

### 3.  Funktionswerte  

\[
f\!\left(\tfrac12,\tfrac32\right)=\tfrac12+\tfrac32 = 2, \qquad
f\!\left(-\tfrac12,-\tfrac32\right)=-2 .
\]

Da die Menge \(E\) nur aus diesen beiden Aufpunkten kritischer Punkte (wegen der glatten, streng konvexen Form der Ellipse) besteht, ist  

\[
\boxed{\max_{E} (x+y)=2}
\]

und das Maximum wird im Punkt  

\[
\boxed{ \left(\frac12,\;\frac32\right) }
\]

attained.

---

### 4.  Alternative Betrachtung (zur Kontrolle)

Parameterisiere die Ellipse mittels  

\[
x=\cos t,\qquad y=\sqrt{3}\,\sin t,\qquad t\in[0,2\pi).
\]

Dann  

\[
f(t)=\cos t+\sqrt{3}\,\sin t
= \sqrt{1+3}\;\sin\!\left(t+\varphi\right)
=2\;\sin\!\left(t+\varphi\right)
\]

mit einer Phasenverschiebung \(\varphi\). Der maximale Wert von \(f(t)\) ist also \(2\), erreicht wenn \(\sin(t+\varphi)=1\), also bei \(t=\pi/3\). Das liefert exakt \((x,y)=(\frac12,\frac32)\), was die vorherige Berechnung bestätigt.

---

**Ergebnis:** Der maximale Funktionswert von \(f(x,y)=x+y\) auf der Ellipse \(x^{2}+\frac13y^{2}=1\) ist \(2\), realisiert im Punkt \(\bigl(\tfrac12,\tfrac32\bigr)\).
