**Answer to Problem 3 – Question A2**  
*(Grad ∇f und Hesse‑Matrix Hf von* \(f(x,y)=\sin x\;\cos y\) *auf* \((-3,3)\times(-3,3)\))*  

---

### 1.  Gradient \(\nabla f\)

Der Gradient ist definiert als der Vektor der ersten partiellen Ableitungen:

\[
\nabla f(x,y)=\bigl(\partial_{x}f(x,y),\,\partial_{y}f(x,y)\bigr)^{\!\top}.
\]

#### 1.1  Partielle Ableitung nach \(x\)

\[
\partial_{x}f(x,y)=\frac{\partial}{\partial x}\bigl(\sin x\;\cos y\bigr)
                 =\bigl(\cos x\bigr)\,\cos y
                 =\cos x\;\cos y .
\]

Hier wurde die Produktregel verwendet; \(\cos y\) ist wegen der Unabhängigkeit von \(x\) eine Konstante.

#### 1.2  Partielle Ableitung nach \(y\)

\[
\partial_{y}f(x,y)=\frac{\partial}{\partial y}\bigl(\sin x\;\cos y\bigr)
                 =\sin x\;\bigl(-\sin y\bigr)
                 =-\,\sin x\;\sin y .
\]

Damit lautet der Gradient für jedes \((x,y)\in(-3,3)^2\):

\[
\boxed{\displaystyle 
\nabla f(x,y)=
\begin{pmatrix}
\cos x\,\cos y\\[4pt]
-\,\sin x\,\sin y
\end{pmatrix}} .
\]

---

### 2.  Hessische Matrix \(H_f\)

Die Hessische ist die quadratische Matrix der zweiten partiellen Ableitungen:

\[
H_f(x,y)=\begin{pmatrix}
\displaystyle\frac{\partial^2 f}{\partial x^2}&
\displaystyle\frac{\partial^2 f}{\partial x\,\partial y}\\[8pt]
\displaystyle\frac{\partial^2 f}{\partial y\,\partial x}&
\displaystyle\frac{\partial^2 f}{\partial y^2}
\end{pmatrix}.
\]

Wir berechnen jede Komponente einzeln.

#### 2.1  Zweite Ableitung nach \(x\)

\[
\frac{\partial^2 f}{\partial x^2}
   =\frac{\partial}{\partial x}\bigl(\cos x\,\cos y\bigr)
   =(-\sin x)\,\cos y
   =-\,\sin x\,\cos y .
\]

#### 2.2  Gemischte Ableitung \(\partial_{x}\partial_{y} f\)

\[
\frac{\partial^2 f}{\partial x\,\partial y}
   =\frac{\partial}{\partial y}\bigl(\cos x\,\cos y\bigr)
   =\cos x\,(-\sin y)
   =-\,\cos x\,\sin y .
\]

Wegen der Schwarz’schen Symmetrie (die Teil­ableitungen sind stetig, siehe Teil A) gilt auch  
\(\partial_{y}\partial_{x}f =\partial_{x}\partial_{y}f\).

#### 2.3  Zweite Ableitung nach \(y\)

\[
\frac{\partial^2 f}{\partial y^2}
   =\frac{\partial}{\partial y}\bigl(-\sin x\,\sin y\bigr)
   =-\,\sin x\,\cos y .
\]

---

### 3.  Zusammenfassung der Hessischen

\[
\boxed{\displaystyle 
H_f(x,y)=
\begin{pmatrix}
-\,\sin x\,\cos y & -\,\cos x\,\sin y \\[6pt]
-\,\cos x\,\sin y & -\,\sin x\,\cos y
\end{pmatrix}} .
\]

Beide Zeilen (bzw. Spalten) sind identisch, weil die gemischten Ableitungen gleich sind.

---

### 4.  Hinweis zur Gültigkeit

Alle partiellen Ableitungen bis zur zweiten Ordnung existieren (sie sind Produkte von Sinus‑ und Kosinus‑Funktionen) und sind auf dem gesamten offenen Rechteck \((-3,3)\times(-3,3)\) stetig. Damit ist die obige Berechnung korrekt und definiert \(\nabla f\) sowie \(H_f\) für **alle** Punkte im Definitionsbereich von \(f\). ∎
