Für \(f(x,y)=\sin(x)\cos(y)\) gilt auf dem gesamten Definitionsbereich \((-3,3)\times(-3,3)\):

\[
\nabla f(x,y)
=
\begin{pmatrix}
\partial_x f(x,y)\\[2mm]
\partial_y f(x,y)
\end{pmatrix}
=
\begin{pmatrix}
\cos(x)\cos(y)\\[2mm]
-\sin(x)\sin(y)
\end{pmatrix}.
\]

Denn bei der partiellen Ableitung nach \(x\) ist \(y\) konstant, also
\[
\partial_x f(x,y)=\cos(x)\cos(y),
\]
und bei der partiellen Ableitung nach \(y\) ist \(x\) konstant, also
\[
\partial_y f(x,y)=\sin(x)\,(-\sin(y))=-\sin(x)\sin(y).
\]

Die Hessische Matrix ist
\[
H_f(x,y)=
\begin{pmatrix}
\partial_{xx} f(x,y) & \partial_{xy} f(x,y)\\[2mm]
\partial_{yx} f(x,y) & \partial_{yy} f(x,y)
\end{pmatrix}.
\]
Es gilt
\[
\partial_{xx} f(x,y)
=
\partial_x\bigl(\cos(x)\cos(y)\bigr)
=
-\sin(x)\cos(y),
\]
\[
\partial_{xy} f(x,y)
=
\partial_y\bigl(\cos(x)\cos(y)\bigr)
=
-\cos(x)\sin(y),
\]
\[
\partial_{yx} f(x,y)
=
\partial_x\bigl(-\sin(x)\sin(y)\bigr)
=
-\cos(x)\sin(y),
\]
und
\[
\partial_{yy} f(x,y)
=
\partial_y\bigl(-\sin(x)\sin(y)\bigr)
=
-\sin(x)\cos(y).
\]
Also
\[
H_f(x,y)
=
\begin{pmatrix}
-\sin(x)\cos(y) & -\cos(x)\sin(y)\\[2mm]
-\cos(x)\sin(y) & -\sin(x)\cos(y)
\end{pmatrix}.
\]

Damit sind für alle \((x,y)\in(-3,3)\times(-3,3)\) der Gradient und die Hessische von \(f\) bestimmt.
