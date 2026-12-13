# Aufgabe A3 – Potentialfunktion \(g\) für \(H=F+3G\)

---

## 1.  Das Feld \(H\)

Aus Teil A2 ist \(\lambda = 3\).  

\[
G(x,y,z)=(0,\,z,\,0),\qquad 3G=(0,\,3z,\,0).
\]

Damit

\[
H=F+3G
   =\bigl(P,\;Q+3z,\;R\bigr)
   =\bigl(P,\;xz+3z,\;R\bigr),
\]

wobei  

\[
\begin{aligned}
P(x,y,z) & = yz-\log (z^{2}+1)\,\sin x,\\[4pt]
Q(x,y,z) & = xz,\\[4pt]
R(x,y,z) & = xy+3y+\frac{2z\cos x}{z^{2}+1}.
\end{aligned}
\]

Also hat \(H\) die Komponenten  

\[
\boxed{\;
H(x,y,z)=\bigl( yz-\log (z^{2}+1)\sin x,\;
                z(x+3),\;
                xy+3y+\tfrac{2z\cos x}{z^{2}+1}\bigr)\; }.
\]

Da \(\operatorname{curl}H\equiv\mathbf0\) (Teil A2) ist \(H\) ein Gradientenfeld, d.h. es existiert ein Skalarfeld \(g\) mit \(\nabla g = H\).

---

## 2.  Bestimmung von \(g\)

Wir lösen die Gleichungen  

\[
\frac{\partial g}{\partial x}=P,\qquad
\frac{\partial g}{\partial y}=z(x+3),\qquad
\frac{\partial g}{\partial z}=R.
\]

### 2.1 Integration nach \(x\)

\[
\begin{aligned}
\frac{\partial g}{\partial x}
   &= yz-\log (z^{2}+1)\sin x,\\
g(x,y,z)
   &=\int\!\bigl[yz-\log (z^{2}+1)\sin x\bigr]\;dx\\
   &= xyz+\log (z^{2}+1)\cos x +C(y,z),
\end{aligned}
\]

wobei \(C\) noch eine Funktion von \(y,z\) ist (das Integralkonstante kann von den übrigen Variablen abhängen).

### 2.2 Ableitung nach \(y\)

\[
\frac{\partial g}{\partial y}= xz + C_y(y,z).
\]

Dies muss gleich \(z(x+3)\) sein, also

\[
xz + C_y(y,z)=zx+3z\quad\Longrightarrow\quad C_y(y,z)=3z.
\]

Integration nach \(y\):

\[
C(y,z)=3zy + D(z),
\]

wobei \(D\) nur von \(z\) abhängt.

### 2.3 Ableitung nach \(z\)

Jetzt ist  

\[
g(x,y,z)= xyz+\log (z^{2}+1)\cos x + 3zy + D(z).
\]

Wir berechnen

\[
\begin{aligned}
\frac{\partial g}{\partial z}
&= xy
   +\frac{2z}{z^{2}+1}\cos x
   +3y
   + D'(z)\\[4pt]
&= xy+3y+\frac{2z\cos x}{z^{2}+1}+D'(z).
\end{aligned}
\]

Diese Ableitung muss mit \(R\) übereinstimmen:

\[
R=xy+3y+\frac{2z\cos x}{z^{2}+1}.
\]

Daraus folgt \(D'(z)=0\), also ist \(D\) konstant. Wir können die additive Konstante weglassen (Potentiale sind bis auf eine Konstanten eindeutig).

---

## 3.  Ergebnis

Ein Potential für \(H\) ist therefore

\[
\boxed{\,g(x,y,z)= xyz + 3yz + \cos x \,\log (z^{2}+1)\, }.
\]

Man überprüft leicht:

\[
\begin{aligned}
\partial_x g &= yz - \log(z^{2}+1)\sin x = H_1,\\
\partial_y g &= xz + 3z = H_2,\\
\partial_z g &= xy + 3y + \dfrac{2z\cos x}{z^{2}+1}= H_3,
\end{aligned}
\]

womit \(\nabla g = H\) gilt.  

Damit ist \(g\) das gesuchte Skalarpotential (bis auf eine additive Konstante). ∎
