**Potential für \(H\)**  

Wir haben aus Teil A2 den Wert  

\[
\lambda = 3 ,\qquad 
H = F + 3G .
\]

Damit lautet das Vektorfeld  

\[
\begin{aligned}
H_1(x,y,z) &= yz-\log (z^{2}+1)\,\sin x ,\\[2pt]
H_2(x,y,z) &= xz+3z = z\,(x+3),\\[2pt]
H_3(x,y,z) &= xy+3y+\frac{2z\cos x}{z^{2}+1}.
\end{aligned}
\]

Wir suchen ein Skalarfeld \(g:\mathbb{R}^{3}\to\mathbb{R}\) mit  

\[
\nabla g = H,\qquad 
\partial_x g = H_1,\; \partial_y g = H_2,\; \partial_z g = H_3 .
\]

---

### 1. Integration nach \(x\)

\[
\partial_x g = yz-\log (z^{2}+1)\,\sin x .
\]

Integration bezüglich \(x\) liefert

\[
\begin{aligned}
g(x,y,z) &= \int\bigl(yz-\log (z^{2}+1)\sin x\bigr)\,dx \\
         &= xyz + \log (z^{2}+1)\cos x + \Phi(y,z),
\end{aligned}
\]

wobei \(\Phi(y,z)\) eine beliebige Funktion ist, die nur von \(y\) und \(z\) abhängt.

---

### 2. Bestimmung von \(\Phi\) durch \(\partial_y g = H_2\)

\[
\partial_y g = xz + \partial_y\Phi(y,z) \stackrel{!}= z(x+3)=xz+3z .
\]

Daraus folgt

\[
\partial_y\Phi(y,z)=3z\quad\Longrightarrow\quad 
\Phi(y,z)=3zy+\Psi(z),
\]

wobei \(\Psi\) nur von \(z\) abhängt.

---

### 3. Bestimmung von \(\Psi\) durch \(\partial_z g = H_3\)

Jetzt ist

\[
\begin{aligned}
g(x,y,z) &= xyz + \log (z^{2}+1)\cos x + 3zy + \Psi(z),\\[4pt]
\partial_z g &= xy + 3y + \frac{2z\cos x}{z^{2}+1} + \Psi'(z).
\end{aligned}
\]

Die Bedingung \(\partial_z g = H_3\) verlangt

\[
xy + 3y + \frac{2z\cos x}{z^{2}+1} + \Psi'(z) 
   = xy + 3y + \frac{2z\cos x}{z^{2}+1},
\]

also \(\Psi'(z)=0\). Damit ist \(\Psi(z)=C\) (Konstante).

---

### 4. Gesuchtes Potential

Wir können die additive Konstante \(C\) beliebig wählen (z. B. \(C=0\)). Das Potential für \(H\) ist somit

\[
\boxed{\,g(x,y,z)= xyz + 3yz + \cos x \,\log\!\bigl(z^{2}+1\bigr) + C\,}.
\]

Man überprüft leicht, dass

\[
\partial_x g = yz-\log (z^{2}+1)\sin x = H_1,\qquad
\partial_y g = z(x+3)= H_2,\qquad
\partial_z g = xy+3y+\frac{2z\cos x}{z^{2}+1}= H_3,
\]

also \(\nabla g = H\). Damit ist \(g\) ein korrektes Potential von \(H\). ∎
