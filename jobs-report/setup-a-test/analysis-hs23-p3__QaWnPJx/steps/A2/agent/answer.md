\[
f(x,y)=\sin x\cos y.
\]

**Gradient.**  
Die partiellen Ableitungen erster Ordnung sind
\[
f_x(x,y)=\cos x\cos y,
\qquad
f_y(x,y)=-\sin x\sin y.
\]
Damit ist
\[
\nabla f(x,y)
=
\begin{pmatrix}
\cos x\cos y\\[2mm]
-\sin x\sin y
\end{pmatrix}.
\]

**Hessische Matrix.**  
Die zweiten partiellen Ableitungen sind
\[
f_{xx}(x,y)=-\sin x\cos y,
\]
\[
f_{xy}(x,y)=-\cos x\sin y,
\]
\[
f_{yx}(x,y)=-\cos x\sin y,
\]
\[
f_{yy}(x,y)=-\sin x\cos y.
\]
Also ist die Hessische von \(f\)
\[
H_f(x,y)
=
\begin{pmatrix}
f_{xx}(x,y) & f_{xy}(x,y)\\[2mm]
f_{yx}(x,y) & f_{yy}(x,y)
\end{pmatrix}
=
\begin{pmatrix}
-\sin x\cos y & -\cos x\sin y\\[2mm]
-\cos x\sin y & -\sin x\cos y
\end{pmatrix}.
\]

Diese Formeln gelten für alle \((x,y)\in(-3,3)\times(-3,3)\).
