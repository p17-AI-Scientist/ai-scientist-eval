

Um zu zeigen, dass das Vektorfeld $F$ nicht konservativ ist, nutzen wir die notwendige Bedingung, dass die Rotation (der Curl) eines konservativen Vektorfelds identisch verschwinden muss. Da $F$ auf ganz $\mathbb{R}^3$ definiert und stetig differenzierbar ist, gilt:

$$F \text{ ist konservativ } \implies \nabla \times F = \vec{0}.$$

Wir berechnen die erste Komponente der Rotation von $F$. Sei $F = (F_1, F_2, F_3)^T$ mit:
\begin{align*}
F_1(x, y, z) &= yz - \ln(z^2 + 1)\sin(x) \\
F_2(x, y, z) &= xz \\
F_3(x, y, z) &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}
\end{align*}

Die erste Komponente der Rotation ist definiert als:
$$(\nabla \times F)_1 = \frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z}$$

Wir bestimmen die benötigten partiellen Ableitungen:
1. $\displaystyle \frac{\partial F_3}{\partial y} = \frac{\partial}{\partial y} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3$
2. $\displaystyle \frac{\partial F_2}{\partial z} = \frac{\partial}{\partial z} (xz) = x$

Einsetzen in die Formel für die Rotation ergibt:
$$(\nabla \times F)_1 = (x + 3) - x = 3$$

Da die erste Komponente der Rotation überall gleich $3$ ist, gilt insgesamt:
$$\nabla \times F = \begin{pmatrix} 3 \\ * \\ * \end{pmatrix} \neq \vec{0}$$

Da die Rotation von $F$ nicht identisch verschwindet, ist $F$ nicht konservativ.