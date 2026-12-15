```markdown
### Taylorpolynom zweiter Ordnung

Das zweite Taylorpolynom der Funktion \( f(x, y) = \ln(1 + \sin(x) + y) \cdot e^{y^2} \) um den Punkt \((0, 0)\) ist gegeben durch:

\[
P_2(x, y) = f(0, 0) + f_x(0, 0) \cdot x + f_y(0, 0) \cdot y + \frac{1}{2} \left( f_{xx}(0, 0) \cdot x^2 + 2 f_{xy}(0, 0) \cdot x y + f_{yy}(0, 0) \cdot y^2 \right)
\]

Berechnung der notwendigen partiellen Ableitungen:

1. \( f(0, 0) = \ln(1 + \sin(0) + 0) \cdot e^{0^2} = \ln(1) \cdot 1 = 0 \)
2. \( f_x(x, y) = \frac{\cos(x)}{1 + \sin(x) + y} \cdot e^{y^2} \)
   \( f_x(0, 0) = \frac{\cos(0)}{1 + \sin(0) + 0} \cdot e^{0^2} = 1 \)
3. \( f_y(x, y) = \frac{1}{1 + \sin(x) + y} \cdot e^{y^2} + \ln(1 + \sin(x) + y) \cdot 2 y e^{y^2} \)
   \( f_y(0, 0) = \frac{1}{1 + \sin(0) + 0} \cdot e^{0^2} + \ln(1 + \sin(0) + 0) \cdot 0 \cdot e^{0^2} = 1 \)
4. \( f_{xx}(x, y) = -\frac{\sin(x) \cos(x)}{(1 + \sin(x) + y)^2} \cdot e^{y^2} \)
   \( f_{xx}(0, 0) = -\frac{\sin(0) \cos(0)}{(1 + \sin(0) + 0)^2} \cdot e^{0^2} = 0 \)
5. \( f_{xy}(x, y) = -\frac{\cos(x)}{(1 + \sin(x) + y)^2} \cdot e^{y^2} + \frac{\cos(x)}{1 + \sin(x) + y} \cdot 2 y e^{y^2} + \frac{1}{1 + \sin(x) + y} \cdot 2 y e^{y^2} + \ln(1 + \sin(x) + y) \cdot 2 e^{y^2} + \ln(1 + \sin(x) + y) \cdot 2 y^2 e^{y^2} \)
   \( f_{xy}(0, 0) = -\frac{\cos(0)}{(1 + \sin(0) + 0)^2} \cdot e^{0^2} + \frac{\cos(0)}{1 + \sin(0) + 0} \cdot 0 + \frac{1}{1 + \sin(0) + 0} \cdot 0 + \ln(1 + \sin(0) + 0) \cdot 2 e^{0^2} + \ln(1 + \sin(0) + 0) \cdot 0 = -1 \)
6. \( f_{yy}(x, y) = -\frac{1}{(1 + \sin(x) + y)^2} \cdot e^{y^2} + \frac{2 y}{1 + \sin(x) + y} \cdot e^{y^2} + \frac{2 y}{1 + \sin(x) + y} \cdot e^{y^2} + \ln(1 + \sin(x) + y) \cdot 4 y e^{y^2} + \ln(1 + \sin(x) + y) \cdot 4 y^2 e^{y^2} + 2 \ln(1 + \sin(x) + y) \cdot e^{y^2} \)
   \( f_{yy}(0, 0) = -\frac{1}{(1 + \sin(0) + 0)^2} \cdot e^{0^2} + \frac{0}{1 + \sin(0) + 0} \cdot e^{0^2} + \frac{0}{1 + \sin(0) + 0} \cdot e^{0^2} + \ln(1 + \sin(0) + 0) \cdot 0 + \ln(1 + \sin(0) + 0) \cdot 0 + 2 \ln(1 + \sin(0) + 0) \cdot e^{0^2} = -1 \)

Einsetzen der Werte in das Taylorpolynom:

\[
P_2(x, y) = 0 + 1 \cdot x + 1 \cdot y + \frac{1}{2} \left( 0 \cdot x^2 + 2 \cdot (-1) \cdot x y + (-1) \cdot y^2 \right) = x + y - x y - \frac{1}{2} y^2
\]

### Hessische Matrix

Die Hessische Matrix der Funktion \( f(x, y) \) bei \((0, 0)\) ist:

\[
H(0, 0) = \begin{pmatrix}
f_{xx}(0, 0) & f_{xy}(0, 0) \\
f_{yx}(0, 0) & f_{yy}(0, 0)
\end{pmatrix} = \begin{pmatrix}
0 & -1 \\
-1 & -1
\end{pmatrix}
\]
```
