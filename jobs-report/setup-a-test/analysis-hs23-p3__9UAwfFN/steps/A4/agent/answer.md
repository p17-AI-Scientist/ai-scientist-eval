Die kritischen Punkte sind nach A3
\[
\left(\frac{\pi}{2},0\right),\quad
\left(-\frac{\pi}{2},0\right),\quad
\left(0,\frac{\pi}{2}\right),\quad
\left(0,-\frac{\pi}{2}\right).
\]
Nach A2 ist die Hessische Matrix
\[
H_f(x,y)=
\begin{pmatrix}
-\sin(x)\cos(y) & -\cos(x)\sin(y)\\[2mm]
-\cos(x)\sin(y) & -\sin(x)\cos(y)
\end{pmatrix}.
\]

**1. Punkt \(\left(\frac{\pi}{2},0\right)\):**
\[
H_f\!\left(\frac{\pi}{2},0\right)
=
\begin{pmatrix}
-1 & 0\\
0 & -1
\end{pmatrix}.
\]
Diese Matrix ist negativ definit, denn ihre Eigenwerte sind beide \(-1<0\). Also liegt ein striktes lokales Maximum vor.

**2. Punkt \(\left(-\frac{\pi}{2},0\right)\):**
\[
H_f\!\left(-\frac{\pi}{2},0\right)
=
\begin{pmatrix}
1 & 0\\
0 & 1
\end{pmatrix}.
\]
Diese Matrix ist positiv definit, denn ihre Eigenwerte sind beide \(1>0\). Also liegt ein striktes lokales Minimum vor.

**3. Punkt \(\left(0,\frac{\pi}{2}\right)\):**
\[
H_f\!\left(0,\frac{\pi}{2}\right)
=
\begin{pmatrix}
0 & -1\\
-1 & 0
\end{pmatrix}.
\]
Die Determinante ist
\[
\det H_f\!\left(0,\frac{\pi}{2}\right)=0\cdot 0-(-1)(-1)=-1<0.
\]
Damit ist die Hessische Matrix indefinit; insbesondere hat sie einen positiven und einen negativen Eigenwert. Also liegt ein Sattelpunkt vor.

**4. Punkt \(\left(0,-\frac{\pi}{2}\right)\):**
\[
H_f\!\left(0,-\frac{\pi}{2}\right)
=
\begin{pmatrix}
0 & 1\\
1 & 0
\end{pmatrix}.
\]
Die Determinante ist
\[
\det H_f\!\left(0,-\frac{\pi}{2}\right)=0\cdot 0-1\cdot 1=-1<0.
\]
Auch diese Hessische Matrix ist indefinit. Also liegt ein Sattelpunkt vor.

Zusammenfassend gilt:
\[
\boxed{
\begin{aligned}
&\left(\frac{\pi}{2},0\right) &&\text{lokales Maximum,}\\
&\left(-\frac{\pi}{2},0\right) &&\text{lokales Minimum,}\\
&\left(0,\frac{\pi}{2}\right) &&\text{Sattelpunkt,}\\
&\left(0,-\frac{\pi}{2}\right) &&\text{Sattelpunkt.}
\end{aligned}}
\]
