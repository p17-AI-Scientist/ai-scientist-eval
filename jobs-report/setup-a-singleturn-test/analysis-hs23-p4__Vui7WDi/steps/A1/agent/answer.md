## Lösung zu Aufgabe A1  

Gegeben sei das Vektorfeld  

\[
F(x,y,z)=\bigl(P,Q,R\bigr)=\Bigl(yz-\log (z^{2}+1)\,\sin x,\; xz,\; xy+3y+\frac{2z\cos x}{z^{2}+1}\Bigr) .
\]

Da \(\log (z^{2}+1)\) für alle \(z\in\mathbb{R}\) definiert und differenzierbar ist, ist \(F\) eine \(\mathcal{C}^{1}\)-Abbildung auf ganz \(\mathbb{R}^{3}\).  
Der Definitionsbereich \(\mathbb{R}^{3}\) ist einfach zusammenhängend. Für ein \(\mathcal{C}^{1}\)-Vektorfeld gelten deshalb die Äquivalenzen  

\[
F\text{ ist konservativ}\quad\Longleftrightarrow\quad \operatorname{curl}F\equiv 0 .
\]

Wir bestimmen also die Rotation (Curl) von \(F\).

\[
\operatorname{curl}F=
\begin{pmatrix}
\partial _y R-\partial _z Q\\[4pt]
\partial _z P-\partial _x R\\[4pt]
\partial _x Q-\partial _y P
\end{pmatrix}.
\]

### 1.  Erste Komponente  

\[
\partial _y R = \partial _y\!\bigl(xy+3y+\tfrac{2z\cos x}{z^{2}+1}\bigr)=x+3,
\qquad
\partial _z Q = \partial _z(xz)=x .
\]

Daraus folgt  

\[
(\operatorname{curl}F)_1 = (x+3)-x = 3 .
\]

### 2.  Zweite Komponente  

\[
\partial _z P = \partial _z\!\bigl(yz-\log (z^{2}+1)\sin x\bigr)=y-\frac{2z}{z^{2}+1}\sin x,
\]

\[
\partial _x R = \partial _x\!\bigl(xy+3y+\tfrac{2z\cos x}{z^{2}+1}\bigr)=y-\frac{2z\sin x}{z^{2}+1}.
\]

Somit  

\[
(\operatorname{curl}F)_2 =\Bigl(y-\frac{2z}{z^{2}+1}\sin x\Bigr)-\Bigl(y-\frac{2z}{z^{2}+1}\sin x\Bigr)=0 .
\]

### 3.  Dritte Komponente  

\[
\partial _x Q = \partial _x (xz)=z ,
\qquad
\partial _y P = \partial _y\!\bigl(yz-\log (z^{2}+1)\sin x\bigr)=z .
\]

Damit  

\[
(\operatorname{curl}F)_3 = z - z = 0 .
\]

### 4.  Ergebnis  

\[
\operatorname{curl}F(x,y,z)=\begin{pmatrix}3\\0\\0\end{pmatrix}\neq\mathbf{0}
\qquad\text{für alle }(x,y,z)\in\mathbb{R}^{3}.
\]

Da die Rotation des Feldes nicht identisch Null ist, kann \(F\) **nicht** konservativ sein.

\[
\boxed{\;F\text{ ist auf }\mathbb{R}^{3}\text{ nicht konservativ.}\;}
\]
