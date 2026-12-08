

Zur Berechnung des Gradienten und der Hessschen Matrix leiten wir $f(x,y)=\sin(x)\cos(y)$ schrittweise ab.

**1. Erste partielle Ableitungen**
$$
\frac{\partial f}{\partial x}(x,y) = \cos(x)\cos(y), \qquad 
\frac{\partial f}{\partial y}(x,y) = \sin(x)(-\sin(y)) = -\sin(x)\sin(y).
$$

**2. Gradient**
Der Gradient von $f$ ist der Vektor der ersten partiellen Ableitungen:
$$
\nabla f(x,y) = \begin{pmatrix} \dfrac{\partial f}{\partial x}(x,y) \\[6pt] \dfrac{\partial f}{\partial y}(x,y) \end{pmatrix} = \begin{pmatrix} \cos(x)\cos(y) \\ -\sin(x)\sin(y) \end{pmatrix}.
$$

**3. Zweite partielle Ableitungen**
Wir differenzieren die ersten Ableitungen erneut:
$$
\begin{aligned}
\frac{\partial^2 f}{\partial x^2}(x,y) &= \frac{\partial}{\partial x}\bigl(\cos(x)\cos(y)\bigr) = -\sin(x)\cos(y), \\[4pt]
\frac{\partial^2 f}{\partial x\,\partial y}(x,y) &= \frac{\partial}{\partial y}\bigl(\cos(x)\cos(y)\bigr) = \cos(x)(-\sin(y)) = -\cos(x)\sin(y), \\[4pt]
\frac{\partial^2 f}{\partial y\,\partial x}(x,y) &= \frac{\partial}{\partial x}\bigl(-\sin(x)\sin(y)\bigr) = -\cos(x)\sin(y), \\[4pt]
\frac{\partial^2 f}{\partial y^2}(x,y) &= \frac{\partial}{\partial y}\bigl(-\sin(x)\sin(y)\bigr) = -\sin(x)\cos(y).
\end{aligned}
$$
Da $f \in C^\infty$, stimmen die gemischten Ableitungen nach dem Satz von Schwarz überein.

**4. Hesssche Matrix**
Die Hesssche Matrix $H_f(x,y)$ setzt sich aus den zweiten partiellen Ableitungen zusammen:
$$
H_f(x,y) = \begin{pmatrix} 
\dfrac{\partial^2 f}{\partial x^2}(x,y) & \dfrac{\partial^2 f}{\partial x\,\partial y}(x,y) \\[8pt]
\dfrac{\partial^2 f}{\partial y\,\partial x}(x,y) & \dfrac{\partial^2 f}{\partial y^2}(x,y)
\end{pmatrix} = \begin{pmatrix} 
-\sin(x)\cos(y) & -\cos(x)\sin(y) \\[4pt]
-\cos(x)\sin(y) & -\sin(x)\cos(y)
\end{pmatrix}.
$$

Sowohl $\nabla f(x,y)$ als auch $H_f(x,y)$ sind für alle $(x,y) \in (-3,3)\times(-3,3)$ definiert und stetig.