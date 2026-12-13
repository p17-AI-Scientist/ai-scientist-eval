# Aufgabe A1 – Nachweis, dass $F$ nicht konservativ ist  

Gegeben sei das Vektorfeld  

\[
F(x,y,z)=\bigl(P(x,y,z),\,Q(x,y,z),\,R(x,y,z)\bigr)
\]

mit  

\[
\begin{aligned}
P(x,y,z) &= yz-\log (z^{2}+1)\,\sin x,\\[2pt]
Q(x,y,z) &= xz,\\[2pt]
R(x,y,z) &= xy+3y+\frac{2z\cos x}{\,z^{2}+1\,}.
\end{aligned}
\]

Da das Definitionsgebiet $\mathbb{R}^{3}$ einfach zusammenhängend ist, gilt:  

> Ein Vektorfeld $F$ ist genau dann **konservativ** (d.h. ein Gradient eines Skalarfeldes), wenn sein Rotation (Curl) identisch Null ist:
> \[
> \operatorname{curl}F\equiv\mathbf 0 .
> \]

Wir berechnen also $\operatorname{curl}F$.

---

## 1.  Berechnung von $\operatorname{curl}F$

Für $F=(P,Q,R)$ gilt  

\[
\operatorname{curl}F=
\Bigl(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},
      \frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},
      \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr).
\]

### a)  Erste Komponente  

\[
\frac{\partial R}{\partial y}= \frac{\partial}{\partial y}\bigl(xy+3y+\tfrac{2z\cos x}{z^{2}+1}\bigr)=x+3,
\qquad
\frac{\partial Q}{\partial z}= \frac{\partial}{\partial z}(xz)=x.
\]

Daraus folgt  

\[
(\operatorname{curl}F)_{1}= (x+3)-x = 3.
\]

### b)  Zweite Komponente  

\[
\frac{\partial P}{\partial z}= \frac{\partial}{\partial z}\bigl(yz-\log(z^{2}+1)\sin x\bigr)
= y-\frac{2z}{z^{2}+1}\sin x,
\]

\[
\frac{\partial R}{\partial x}= \frac{\partial}{\partial x}\bigl(xy+3y+\tfrac{2z\cos x}{z^{2}+1}\bigr)
= y-\frac{2z}{z^{2}+1}\sin x.
\]

Damit  

\[
(\operatorname{curl}F)_{2}= \bigl(y-\frac{2z}{z^{2}+1}\sin x\bigr)
                           -\bigl(y-\frac{2z}{z^{2}+1}\sin x\bigr)=0.
\]

### c)  Dritte Komponente  

\[
\frac{\partial Q}{\partial x}= \frac{\partial}{\partial x}(xz)=z,
\qquad
\frac{\partial P}{\partial y}= \frac{\partial}{\partial y}\bigl(yz-\log(z^{2}+1)\sin x\bigr)=z.
\]

Somit  

\[
(\operatorname{curl}F)_{3}= z-z =0.
\]

---

## 2.  Ergebnis des Curls

\[
\boxed{\displaystyle \operatorname{curl}F(x,y,z)=\bigl(3,\;0,\;0\bigr)}\qquad\forall\;(x,y,z)\in\mathbb{R}^{3}.
\]

Die erste Komponente des Curls ist die Konstante $3$, also niemals $0$.

---

## 3.  Schlussfolgerung

Da das Definitionsgebiet $\mathbb{R}^{3}$ ein einfach zusammenhängendes Gebiet ist, gilt die notwendige und hinreichende Bedingung für ein konservatives Vektorfeld:

\[
F\ \text{konservativ}\;\Longleftrightarrow\;\operatorname{curl}F\equiv\mathbf 0.
\]

Der oben berechnete Curl ist jedoch **nicht** identisch Null (insbesondere $(\operatorname{curl}F)_1=3\neq0$).  

\[
\Longrightarrow\qquad F\ \text{ist nicht konservativ.}
\]

Damit ist die Behauptung bewiesen. ∎
