Nach A2 gilt für die Hessische Matrix
\[
H_f(x,y)=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
\]
Da \(f\in C^\infty\) ist, liefert der Hessische Test in den kritischen Punkten eine Entscheidung. Alle kritischen Punkte liegen im offenen Definitionsbereich \((-3,3)^2\).

### 1. Punkt \(\left(\frac{\pi}{2},0\right)\)
Es gilt
\[
\sin\frac{\pi}{2}=1,\qquad \cos\frac{\pi}{2}=0,\qquad \cos 0=1,\qquad \sin 0=0.
\]
Damit ist
\[
H_f\!\left(\frac{\pi}{2},0\right)
=
\begin{pmatrix}
-1 & 0\\
0 & -1
\end{pmatrix}.
\]
Diese Matrix ist negativ definit, denn ihre Eigenwerte sind beide \(-1<0\). Folglich ist \(\left(\frac{\pi}{2},0\right)\) ein lokales Maximum. Wegen
\[
f\!\left(\frac{\pi}{2},0\right)=1
\]
handelt es sich um ein lokales Maximum mit Funktionswert \(1\).

### 2. Punkt \(\left(-\frac{\pi}{2},0\right)\)
Hier ist
\[
\sin\!\left(-\frac{\pi}{2}\right)=-1,\qquad \cos\!\left(-\frac{\pi}{2}\right)=0,\qquad \cos 0=1,\qquad \sin 0=0.
\]
Also
\[
H_f\!\left(-\frac{\pi}{2},0\right)
=
\begin{pmatrix}
1 & 0\\
0 & 1
\end{pmatrix}.
\]
Diese Matrix ist positiv definit, denn ihre Eigenwerte sind beide \(1>0\). Daher ist \(\left(-\frac{\pi}{2},0\right)\) ein lokales Minimum. Wegen
\[
f\!\left(-\frac{\pi}{2},0\right)=-1
\]
handelt es sich um ein lokales Minimum mit Funktionswert \(-1\).

### 3. Punkt \(\left(0,\frac{\pi}{2}\right)\)
Es gilt
\[
\sin 0=0,\qquad \cos 0=1,\qquad \cos\frac{\pi}{2}=0,\qquad \sin\frac{\pi}{2}=1.
\]
Damit ist
\[
H_f\!\left(0,\frac{\pi}{2}\right)
=
\begin{pmatrix}
0 & -1\\
-1 & 0
\end{pmatrix}.
\]
Diese Matrix hat die Eigenwerte \(1\) und \(-1\), ist also indefinit. Folglich ist \(\left(0,\frac{\pi}{2}\right)\) ein Sattelpunkt.

### 4. Punkt \(\left(0,-\frac{\pi}{2}\right)\)
Hier ist
\[
\sin 0=0,\qquad \cos 0=1,\qquad \cos\!\left(-\frac{\pi}{2}\right)=0,\qquad \sin\!\left(-\frac{\pi}{2}\right)=-1.
\]
Somit
\[
H_f\!\left(0,-\frac{\pi}{2}\right)
=
\begin{pmatrix}
0 & 1\\
1 & 0
\end{pmatrix}.
\]
Auch diese Matrix hat die Eigenwerte \(1\) und \(-1\), ist also indefinit. Daher ist \(\left(0,-\frac{\pi}{2}\right)\) ein Sattelpunkt.

Zusammenfassend gilt:
\[
\boxed{
\begin{aligned}
&\left(\frac{\pi}{2},0\right) &&\text{ist ein lokales Maximum,}\\
&\left(-\frac{\pi}{2},0\right) &&\text{ist ein lokales Minimum,}\\
&\left(0,\frac{\pi}{2}\right) &&\text{ist ein Sattelpunkt,}\\
&\left(0,-\frac{\pi}{2}\right) &&\text{ist ein Sattelpunkt.}
\end{aligned}}
\]
