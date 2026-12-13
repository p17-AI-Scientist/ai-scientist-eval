**Problem 6 – A4 (2 Punkte)**  

---

### 1.  Jacobimatrix von \(f\)

Für  

\[
f(x,y)=e^{\sin x + y^{2}}
\]

haben wir bereits (Aufgabe A2)

\[
J_f(x,y)=\bigl[\,e^{\sin x+y^{2}}\cos x\;\;,\;\;2y\,e^{\sin x+y^{2}}\,\bigr]\qquad(1\times 2).
\]

---

### 2.  Jacobimatrix von \(g\)

\[
g(t)=\bigl(g_1(t),g_2(t)\bigr)=\bigl(-t,\;\sqrt{\;\ln(t^{2}+4)+\sin t\;}\bigr),\qquad t\in\mathbb R.
\]

Setze  

\[
h(t):=\ln(t^{2}+4)+\sin t, \qquad g_2(t)=\sqrt{h(t)}.
\]

Da \(\ln(t^{2}+4)\ge\ln 4>0\) und \(\sin t\ge-1\), gilt \(h(t)>0\) für alle \(t\); also ist \(g\) überall definiert.

**Ableitungen**

\[
\begin{aligned}
g_1'(t)&=-1,\\[2mm]
g_2'(t)&=\frac{1}{2\sqrt{h(t)}}\,h'(t)
       =\frac{1}{2\sqrt{h(t)}}\Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr).
\end{aligned}
\]

Damit

\[
J_g(t)=\begin{bmatrix}
-1\\[4pt]
\displaystyle\frac{\frac{2t}{t^{2}+4}+ \cos t}{2\sqrt{h(t)}}
\end{bmatrix}
\qquad(2\times 1).
\]

---

### 3.  \(J_f\) an der Stelle \(g(t)\)

Setze \((x,y)=g(t)=\bigl(-t,\sqrt{h(t)}\bigr)\) in (1):

\[
\begin{aligned}
e^{\sin x + y^{2}}
&=e^{\sin(-t)+h(t)}
 =e^{-\sin t + \bigl[\ln(t^{2}+4)+\sin t\bigr]}
 =e^{\ln(t^{2}+4)}=t^{2}+4 .
\end{aligned}
\]

Weiter:

\[
\cos x =\cos(-t)=\cos t,\qquad 
y=\sqrt{h(t)}.
\]

Somit

\[
J_f\bigl(g(t)\bigr)=\Bigl[\, (t^{2}+4)\cos t\;\;,\;\;2\sqrt{h(t)}\,(t^{2}+4)\Bigr]
\qquad(1\times 2).
\]

---

### 4.  Produkt \(J_f(g(t))\;J_g(t)\)

\[
\begin{aligned}
J_f(g(t))\,J_g(t)
&= \bigl[ (t^{2}+4)\cos t\;,\;2\sqrt{h(t)}\,(t^{2}+4) \bigr]
   \begin{bmatrix}
      -1\\[4pt]
      \displaystyle\frac{\frac{2t}{t^{2}+4}+ \cos t}{2\sqrt{h(t)}}
   \end{bmatrix}\\[6pt]
&= (t^{2}+4)\cos t\,(-1)
   + 2\sqrt{h(t)}\,(t^{2}+4)\,
     \frac{\frac{2t}{t^{2}+4}+ \cos t}{2\sqrt{h(t)}} \\[6pt]
&= -(t^{2}+4)\cos t
   + (t^{2}+4)\Bigl(\frac{2t}{t^{2}+4}+ \cos t\Bigr)\\[6pt]
&= -(t^{2}+4)\cos t + 2t + (t^{2}+4)\cos t\\[6pt]
&= 2t .
\end{aligned}
\]

---

### 5.  Ergebnis  

Für **alle** \(t\in\mathbb R\) (die Definition von \(g\) ist überall gültig) gilt

\[
\boxed{\,J_f\!\bigl(g(t)\bigr)\;J_g(t)=2\,t\,}.
\]

Das Produkt der beiden Jacobimatrizen ist also das Skalar‑Feld \(2t\). ∎
