**A2 – Taylorpolynom 2. Ordnung und Hessematrix von**  
\[
f(x,y)=\ln\bigl(1+\sin x+y\bigr)\,e^{y^{2}}
\qquad\text{in }(0,0)
\]

---

### 1.  Werte und erste Ableitungen in \((0,0)\)

\[
\begin{aligned}
f(0,0) &=\ln(1+0+0)\,e^{0}=0\,.\\[4pt]
g(x,y)&:=\ln(1+\sin x+y),\qquad h(y):=e^{y^{2}},\quad f=g\;h .
\end{aligned}
\]

\[
\begin{aligned}
g_{x}&=\frac{\cos x}{1+\sin x+y}, &
g_{y}&=\frac{1}{1+\sin x+y},\\
h' (y)&=2y\,e^{y^{2}}, &
h(0)&=1,\;h'(0)=0 .
\end{aligned}
\]

\[
\begin{aligned}
f_x &= g_{x}\,h \;\Longrightarrow\; f_x(0,0)=\frac{\cos 0}{1}\cdot1 =1,\\
f_y &= g_{y}\,h+g\,h' \;\Longrightarrow\; f_y(0,0)=\frac{1}{1}\cdot1+0\cdot0 =1 .
\end{aligned}
\]

---

### 2.  Zweite Ableitungen (Hessematrix)

*Für die reine \(x\)-Richtung*

\[
g_{xx}= \frac{-\sin x}{1+\sin x+y}
       -\frac{\cos^{2}x}{(1+\sin x+y)^{2}}
\;\Longrightarrow\; g_{xx}(0,0)=-1 .
\]
Da \(h\) kein \(x\) enthält,  
\[
f_{xx}=g_{xx}\,h \;\Longrightarrow\; f_{xx}(0,0)=-1 .
\]

*Für die reine \(y\)-Richtung*

\[
\begin{aligned}
g_{yy}&= -\frac{1}{(1+\sin x+y)^{2}}\;\Longrightarrow\; g_{yy}(0,0)=-1,\\[2pt]
h''(y)&=2(1+2y^{2})e^{y^{2}}\;\Longrightarrow\; h''(0)=2 .
\end{aligned}
\]

\[
\begin{aligned}
f_{yy}
 &= g_{yy}\,h+2\,g_{y}\,h'+g\,h''\\
 &\xrightarrow{(0,0)} (-1)\cdot1+2\cdot1\cdot0+0\cdot2 = -1 .
\end{aligned}
\]

*Gemischte Ableitungen*

\[
g_{xy}= \frac{\partial}{\partial y}\!\left(\frac{\cos x}{1+\sin x+y}\right)
      = -\frac{\cos x}{(1+\sin x+y)^{2}}
      \;\Longrightarrow\; g_{xy}(0,0)=-1 .
\]

\[
f_{xy}= g_{xy}\,h+g_{x}\,h' \;\Longrightarrow\; f_{xy}(0,0)= -1\cdot1+1\cdot0 = -1 .
\]

Wegen der Schwarz’schen Symmetrie gilt \(f_{yx}=f_{xy}\).

---

#### Hessematrix in \((0,0)\)

\[
H_f(0,0)=
\begin{pmatrix}
f_{xx} & f_{xy}\\[4pt]
f_{yx} & f_{yy}
\end{pmatrix}
=
\begin{pmatrix}
-1 & -1\\
-1 & -1
\end{pmatrix}.
\]

---

### 3.  Zweites Taylor‑Polynom

Das Taylor‑Polynom zweiter Ordnung um \((0,0)\) lautet

\[
\begin{aligned}
T_2(x,y)&= f(0,0)+f_x(0,0)\,x+f_y(0,0)\,y
          +\frac12\begin{pmatrix}x&y\end{pmatrix}
            H_f(0,0)
            \begin{pmatrix}x\\y\end{pmatrix}\\[4pt]
        &= 0 + x + y
          +\frac12\bigl[-x^{2}-2xy-y^{2}\bigr] \\[4pt]
        &= x + y -\frac12\bigl(x^{2}+2xy+y^{2}\bigr)\\[4pt]
        &= x + y -\frac12\,(x+y)^{2}.
\end{aligned}
\]

---

**Antwort:**  

*Das zweite Taylor‑Polynom von* \(f\) *in* \((0,0)\) *ist*  

\[
\boxed{\,T_2(x,y)=x+y-\dfrac12\bigl(x^{2}+2xy+y^{2}\bigr)
      =x+y-\dfrac12\,(x+y)^{2}\,}.
\]

*Die Hessematrix in* \((0,0)\) *ist*  

\[
\boxed{\,H_f(0,0)=\begin{pmatrix}-1&-1\\-1&-1\end{pmatrix}.\,}
\]
