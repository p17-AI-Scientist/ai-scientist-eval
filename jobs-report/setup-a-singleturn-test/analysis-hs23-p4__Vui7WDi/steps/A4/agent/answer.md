**Problem A4 – Berechnung von \(\displaystyle \int_{\gamma}F\cdot d\vec s\)**  

---

### 1.  Vorbereitung  

Aus Teil A2 wurde bereits bestimmt, dass  

\[
\lambda = 3 ,\qquad 
H:=F+3G
\]

ein konservatives Feld ist.  
In Teil A3 haben wir ein Potential \(g\) von \(H\) gefunden:

\[
\boxed{g(x,y,z)=xyz+3yz+\cos x\;\log (z^{2}+1)} ,
\qquad \nabla g = H .
\]

Damit gilt für jede glatte Kurve \(\sigma\)

\[
\int_{\sigma} H\cdot d\vec s = g(\sigma(1))-g(\sigma(0)) .
\tag{1}
\]

Da \(F = H-3G\),

\[
\int_{\gamma} F\cdot d\vec s
= \int_{\gamma} H\cdot d\vec s\;-\;3\int_{\gamma} G\cdot d\vec s .
\tag{2}
\]

Wir berechnen die beiden Terme separat.

---

### 2.  Das Potential‑Term \(\displaystyle \int_{\gamma} H\cdot d\vec s\)

Die Kurve ist  

\[
\gamma(t)=\Bigl(\tfrac{\pi}{2}\cos(100\pi t),\;e^{-t^{2}},\;e^{t^{2}}\Bigr),
\qquad t\in[0,1].
\]

Endpunkte:

\[
\begin{aligned}
\gamma(0)&=\Bigl(\tfrac{\pi}{2},\,1,\,1\Bigr),\\[2pt]
\gamma(1)&=\Bigl(\tfrac{\pi}{2},\,e^{-1},\,e\Bigr).
\end{aligned}
\]

Für \(x=\frac{\pi}{2}\) ist \(\cos x =0\); deshalb fällt im Potential der Term
\(\cos x\,\log(z^{2}+1)\) weg und

\[
g(x,y,z)=yz\,(x+3).
\]

Damit

\[
\begin{aligned}
g(\gamma(0)) &= 1\cdot1\Bigl(\tfrac{\pi}{2}+3\Bigr)=\tfrac{\pi}{2}+3,\\[4pt]
g(\gamma(1)) &= (e^{-1}\cdot e)\Bigl(\tfrac{\pi}{2}+3\Bigr)
               =1\cdot\Bigl(\tfrac{\pi}{2}+3\Bigr)=\tfrac{\pi}{2}+3 .
\end{aligned}
\]

Folglich

\[
\boxed{\displaystyle \int_{\gamma} H\cdot d\vec s
      = g(\gamma(1))-g(\gamma(0)) =0 } .
\tag{3}
\]

---

### 3.  Das Integral \(\displaystyle \int_{\gamma} G\cdot d\vec s\)

\(G(x,y,z)=(0,z,0)\).  
Wir benötigen die Ableitung \(\gamma'(t)\):

\[
\begin{aligned}
\gamma_1'(t)&= -50\pi^{2}\sin(100\pi t),\\
\gamma_2'(t)&= -2t\,e^{-t^{2}},\\
\gamma_3'(t)&= 2t\,e^{t^{2}} .
\end{aligned}
\]

Damit

\[
G(\gamma(t))\cdot\gamma'(t)=
(0,\;e^{t^{2}},\;0)\cdot\bigl(\gamma_1',\gamma_2',\gamma_3'\bigr)
= e^{t^{2}}\bigl(-2t\,e^{-t^{2}}\bigr)= -2t .
\]

Somit

\[
\boxed{\displaystyle 
\int_{0}^{1} G(\gamma(t))\cdot\gamma'(t)\,dt
= \int_{0}^{1} (-2t)\,dt = -1 } .
\tag{4}
\]

---

### 4.  Endresultat für \(\displaystyle \int_{\gamma}F\cdot d\vec s\)

Setzt man (3) und (4) in (2) ein, erhält man

\[
\int_{\gamma} F\cdot d\vec s
= 0\;-\;3\bigl(-1\bigr)=\boxed{\,3\,}.
\]

---

**Ergebnis:**  

\[
\boxed{\displaystyle \int_{\gamma}F(s)\cdot d\vec s = 3 } .
\]
