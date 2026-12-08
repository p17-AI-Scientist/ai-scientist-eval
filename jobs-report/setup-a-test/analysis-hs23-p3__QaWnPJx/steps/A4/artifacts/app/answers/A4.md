Die Hessische Matrix von \(f\) ist
\[
H_f(x,y)=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
\]

Wir untersuchen die vier kritischen Punkte.

1. **Punkt \(\left(\frac{\pi}{2},0\right)\).**  
   Hier gilt \(\sin x=1\) und \(\cos y=1\), also
   \[
   H_f\left(\frac{\pi}{2},0\right)
   =
   \begin{pmatrix}
   -1 & 0\\
   0 & -1
   \end{pmatrix}.
   \]
   Diese Matrix ist negativ definit, denn beide Eigenwerte sind \(-1<0\). Daher liegt ein lokales Maximum vor.  
   Tatsächlich ist \(f\left(\frac{\pi}{2},0\right)=1\), und wegen \(|\sin x\cos y|\le 1\) ist dies sogar ein globales Maximum auf dem Definitionsbereich.

2. **Punkt \(\left(-\frac{\pi}{2},0\right)\).**  
   Hier gilt \(\sin x=-1\) und \(\cos y=1\), also
   \[
   H_f\left(-\frac{\pi}{2},0\right)
   =
   \begin{pmatrix}
   1 & 0\\
   0 & 1
   \end{pmatrix}.
   \]
   Diese Matrix ist positiv definit. Daher liegt ein lokales Minimum vor.  
   Es ist \(f\left(-\frac{\pi}{2},0\right)=-1\), und dies ist sogar ein globales Minimum auf dem Definitionsbereich.

3. **Punkt \(\left(0,\frac{\pi}{2}\right)\).**  
   Hier gilt \(\sin x=0\), \(\cos x=1\), \(\sin y=1\), \(\cos y=0\). Somit
   \[
   H_f\left(0,\frac{\pi}{2}\right)
   =
   \begin{pmatrix}
   0 & -1\\
   -1 & 0
   \end{pmatrix}.
   \]
   Die Determinante ist
   \[
   \det H_f\left(0,\frac{\pi}{2}\right)=0-(-1)^2=-1<0.
   \]
   Die Hessische Matrix ist also indefinit; es liegt ein Sattelpunkt vor.

4. **Punkt \(\left(0,-\frac{\pi}{2}\right)\).**  
   Hier gilt \(\sin x=0\), \(\cos x=1\), \(\sin y=-1\), \(\cos y=0\). Also
   \[
   H_f\left(0,-\frac{\pi}{2}\right)
   =
   \begin{pmatrix}
   0 & 1\\
   1 & 0
   \end{pmatrix}.
   \]
   Auch hier ist
   \[
   \det H_f\left(0,-\frac{\pi}{2}\right)=-1<0.
   \]
   Die Hessische Matrix ist indefinit; es liegt ein Sattelpunkt vor.

Zusammenfassend:
\[
\boxed{
\begin{aligned}
&\left(\frac{\pi}{2},0\right) &&\text{lokales Maximum (sogar globales Maximum),}\\
&\left(-\frac{\pi}{2},0\right) &&\text{lokales Minimum (sogar globales Minimum),}\\
&\left(0,\frac{\pi}{2}\right) &&\text{Sattelpunkt,}\\
&\left(0,-\frac{\pi}{2}\right) &&\text{Sattelpunkt.}
\end{aligned}
}
\]
