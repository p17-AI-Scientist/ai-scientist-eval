

Um den Gradienten und die Hessische Matrix von $f(x, y) = \sin(x) \cos(y)$ zu berechnen, bestimmen wir die partiellen Ableitungen erster und zweiter Ordnung.

**Partielle Ableitungen erster Ordnung:**
Die partielle Ableitung von $f$ nach $x$ (unter Behandlung von $y$ als Konstante) lautet:
$$
\frac{\partial f}{\partial x}(x, y) = \frac{\partial}{\partial x} \big( \sin(x) \cos(y) \big) = \cos(x) \cos(y).
$$
Die partielle Ableitung von $f$ nach $y$ (unter Behandlung von $x$ als Konstante) lautet:
$$
\frac{\partial f}{\partial y}(x, y) = \frac{\partial}{\partial y} \big( \sin(x) \cos(y) \big) = \sin(x) \cdot (-\sin(y)) = -\sin(x) \sin(y).
$$

**Gradient:**
Der Gradient von $f$ ist definiert als der Vektor der partiellen Ableitungen erster Ordnung:
$$
\nabla f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) \\ \frac{\partial f}{\partial y}(x, y) \end{pmatrix} = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix}.
$$

**Partielle Ableitungen zweiter Ordnung:**
Wir leiten die bereits berechneten ersten Ableitungen erneut ab:
$$
\begin{aligned}
\frac{\partial^2 f}{\partial x^2}(x, y) &= \frac{\partial}{\partial x} \big( \cos(x) \cos(y) \big) = -\sin(x) \cos(y), \\[6pt]
\frac{\partial^2 f}{\partial x \partial y}(x, y) &= \frac{\partial}{\partial y} \big( \cos(x) \cos(y) \big) = -\cos(x) \sin(y), \\[6pt]
\frac{\partial^2 f}{\partial y \partial x}(x, y) &= \frac{\partial}{\partial x} \big( -\sin(x) \sin(y) \big) = -\cos(x) \sin(y), \\[6pt]
\frac{\partial^2 f}{\partial y^2}(x, y) &= \frac{\partial}{\partial y} \big( -\sin(x) \sin(y) \big) = -\sin(x) \cos(y).
\end{aligned}
$$
Wie erwartet stimmen die gemischten Ableitungen überein ($\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial^2 f}{\partial y \partial x}$), was aufgrund der in Aufgabe A1 gezeigten $C^\infty$-Glattheit von $f$ nach dem Satz von Schwarz garantiert ist.

**Hessische Matrix:**
Die Hessische Matrix von $f$ setzt sich aus den zweiten partiellen Ableitungen zusammen:
$$
H_f(x, y) = \begin{pmatrix} 
\frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\
\frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2}
\end{pmatrix} = \begin{pmatrix} 
-\sin(x) \cos(y) & -\cos(x) \sin(y) \\
-\cos(x) \sin(y) & -\sin(x) \cos(y)
\end{pmatrix}.
$$