# Aufgabe A4 – Berechnung des Wegintegrals  

\[
\int_{\gamma} F(\mathbf s)\;\cdot d\mathbf s ,
\qquad 
\gamma(t)=\Bigl(\, \tfrac{\pi}{2}\cos(100\pi t),\;e^{-t^{2}},\;e^{t^{2}} \Bigr),\;t\in[0,1].
\]

---

## 1.  Vorbereitung  

Im vorherigen Aufgabenteil wurde gezeigt

* das Vektorfeld  
  \[
  H=F+3G,\qquad G(x,y,z)=(0,z,0),
  \]
  **konservativ** ist, d. h. es existiert ein Potential \(g\) mit \(\nabla g = H\);
* ein konkretes Potential ist  
  \[
  g(x,y,z)=xyz+3yz+\cos x\;\log\!\bigl(z^{2}+1\bigr).
  \]

Damit gilt für jede reguläre Kurve \(\sigma\)

\[
\int_{\sigma} H\cdot d\mathbf s = g\bigl(\sigma(1)\bigr)-g\bigl(\sigma(0)\bigr).
\]

Da \(F = H-3G\),

\[
\int_{\gamma} F\cdot d\mathbf s 
   = \int_{\gamma} H\cdot d\mathbf s
     -3\int_{\gamma} G\cdot d\mathbf s .
\tag{1}
\]

Wir berechnen die beiden Terme separat.

---

## 2.  Integral des konservativen Feldes \(H\)

Die Endpunkte der Kurve \(\gamma\) sind

\[
\begin{aligned}
\gamma(0)&=\Bigl(\tfrac{\pi}{2},\,1,\,1\Bigr),\\
\gamma(1)&=\Bigl(\tfrac{\pi}{2},\,e^{-1},\,e\Bigr),
\end{aligned}
\]
weil \(\cos(100\pi)=1\).

Aus \(g(x,y,z)=xyz+3yz+\cos x\log(z^{2}+1)\) und \(\cos\!\bigl(\tfrac{\pi}{2}\bigr)=0\) erhalten wir

\[
\begin{aligned}
g\bigl(\gamma(0)\bigr)
 &=\frac{\pi}{2}\cdot 1\cdot 1 + 3\cdot1\cdot1 +0
   =\frac{\pi}{2}+3,\\[4pt]
g\bigl(\gamma(1)\bigr)
 &=\frac{\pi}{2}\cdot e^{-1}\cdot e + 3\cdot e^{-1}\cdot e +0
   =\frac{\pi}{2}+3 .
\end{aligned}
\]

Beide Werte sind identisch, also

\[
\boxed{\displaystyle \int_{\gamma} H\cdot d\mathbf s = 
       g(\gamma(1))-g(\gamma(0)) = 0 } .
\tag{2}
\]

---

## 3.  Integral des Feldes \(G\)

\(G(x,y,z)=(0,z,0)\).  
Für die Kurve \(\gamma\) gilt

\[
G(\gamma(t))\cdot\gamma'(t)= (0,z(t),0)\cdot\bigl(x'(t),y'(t),z'(t)\bigr)
                           = z(t)\,y'(t).
\]

Wir benötigen \(y'(t)\) und \(z(t)\):

\[
\begin{aligned}
y(t)&=e^{-t^{2}}\;\Longrightarrow\; y'(t)=-2t\,e^{-t^{2}},\\
z(t)&=e^{t^{2}} .
\end{aligned}
\]

Damit

\[
z(t)\,y'(t)=e^{t^{2}}\bigl(-2t\,e^{-t^{2}}\bigr) = -2t.
\]

Das Integral ist elementary:

\[
\int_{0}^{1} z(t)\,y'(t)\,dt = \int_{0}^{1} (-2t)\,dt
= -2\Bigl[\tfrac{t^{2}}{2}\Bigr]_{0}^{1}= -1 .
\]

Also

\[
\boxed{\displaystyle \int_{\gamma} G\cdot d\mathbf s = -1 } .
\tag{3}
\]

---

## 4.  Gesamtes Integral  

Setze (2) und (3) in Gleichung (1) ein:

\[
\int_{\gamma} F\cdot d\mathbf s
 = 0 \;-\;3\bigl(-1\bigr)= 3 .
\]

\[
\boxed{\displaystyle \int_{\gamma} F(\mathbf s)\cdot d\mathbf s = 3 }.
\]

Damit ist das geforderte Wegintegral ermittelt. ∎
