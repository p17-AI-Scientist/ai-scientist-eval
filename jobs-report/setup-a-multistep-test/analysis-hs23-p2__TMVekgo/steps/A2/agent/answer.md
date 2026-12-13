**A2 – Taylor‑Polynom zweiten Grades und Hessische Matrix von**  
\(f(x,y)=\displaystyle\ln\bigl(1+\sin x+y\bigr)\,e^{y^{2}}\) **im Punkt \((0,0)\).**

---

### 1.  Wert und erste Ableitungen von \(f\) in \((0,0)\)

\[
\begin{aligned}
f(0,0)&=\ln\bigl(1+\sin0+0\bigr)\,e^{0}= \ln 1\cdot 1 =0 .
\end{aligned}
\]

Schreibe \(f=g\cdot h\) mit  

\[
g(x,y)=\ln\bigl(1+\sin x+y\bigr),\qquad 
h(y)=e^{y^{2}} .
\]

Die nötigen Ableitungen von \(g\) und \(h\) sind

\[
\begin{aligned}
g_{x}&=\frac{\cos x}{1+\sin x+y}, &
g_{y}&=\frac{1}{1+\sin x+y},\\[4pt]
g_{xx}&=\frac{-\sin x}{1+\sin x+y}
          -\frac{\cos^{2}x}{\bigl(1+\sin x+y\bigr)^{2}},\\[4pt]
g_{yy}&=-\frac{1}{\bigl(1+\sin x+y\bigr)^{2}},&
g_{xy}&=-\frac{\cos x}{\bigl(1+\sin x+y\bigr)^{2}},
\\[4pt]
h_{y}&=2y\,e^{y^{2}},\qquad &
h_{yy}&=2e^{y^{2}}+4y^{2}e^{y^{2}} .
\end{aligned}
\]

Evaluierung in \((0,0)\) (\(\sin0=0,\ \cos0=1\)) liefert  

\[
\begin{aligned}
g(0,0)&=0, & h(0,0)&=1,\\
g_{x}(0,0)&=1, & g_{y}(0,0)&=1,\\
g_{xx}(0,0)&=-1, & g_{yy}(0,0)&=-1, & g_{xy}(0,0)&=-1,\\
h_{y}(0,0)&=0 .
\end{aligned}
\]

Damit

\[
\boxed{\,f_{x}(0,0)=g_{x}(0,0)h(0,0)=1,\qquad 
       f_{y}(0,0)=g_{y}(0,0)h(0,0)=1\,}.
\]

---

### 2.  Zweite Ableitungen (Hessische Matrix)

Für \(f=g\,h\) gilt allgemein  

\[
f_{ij}=g_{ij}h+g_{i}h_{j}+g_{j}h_{i}+g\,h_{ij}\qquad(i,j\in\{x,y\}).
\]

Da \(h_{x}=0\) und \(g(0,0)=0\) vereinfacht sich an \((0,0)\) :

\[
\begin{aligned}
f_{xx}(0,0)&=g_{xx}(0,0)h(0,0)=-1,\\
f_{yy}(0,0)&=g_{yy}(0,0)h(0,0)=-1,\\
f_{xy}(0,0)&=g_{xy}(0,0)h(0,0)=-1\; (=f_{yx}(0,0)).
\end{aligned}
\]

Somit ist die **Hessische Matrix** von \(f\) in \((0,0)\)

\[
\boxed{
H_{f}(0,0)=
\begin{pmatrix}
f_{xx}(0,0) & f_{xy}(0,0)\\[4pt]
f_{yx}(0,0) & f_{yy}(0,0)
\end{pmatrix}
=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}} .
\]

---

### 3.  Taylor‑Polynom zweiten Grades

Das Taylor‑Polynom bis zum Grad 2 um \((0,0)\) lautet

\[
\begin{aligned}
T_{2}(x,y)&=
f(0,0)+f_{x}(0,0)x+f_{y}(0,0)y
+\frac12\Bigl(f_{xx}(0,0)x^{2}+2f_{xy}(0,0)xy+f_{yy}(0,0)y^{2}\Bigr)\\[4pt]
&=0+1\cdot x+1\cdot y
+\frac12\bigl((-1)x^{2}+2(-1)xy+(-1)y^{2}\bigr)\\[4pt]
&=x+y-\frac12\bigl(x^{2}+2xy+y^{2}\bigr)\\[4pt]
&=x+y-\frac12\,(x+y)^{2}.
\end{aligned}
\]

---

## Ergebnis

* **Zweites Taylor‑Polynom** in \((0,0)\):
  \[
  \boxed{T_{2}(x,y)=x+y-\dfrac12\,(x+y)^{2}} .
  \]

* **Hessische Matrix** in \((0,0)\):
  \[
  \boxed{H_{f}(0,0)=\begin{pmatrix}-1&-1\\-1&-1\end{pmatrix}} .
  \]

Alle benötigten Ableitungen wurden explizit berechnet und ausgewertet; damit ist die Aufgabenstellung vollständig beantwortet.
