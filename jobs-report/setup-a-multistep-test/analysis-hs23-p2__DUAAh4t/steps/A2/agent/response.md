

### Berechnung der partiellen Ableitungen bei $(0,0)$

Gegeben ist $f(x,y) = \ln(1 + \sin x + y) \cdot e^{y^2}$.

**Wert an der Stelle $(0,0)$:**
$$f(0,0) = \ln(1 + \sin 0 + 0) \cdot e^{0} = \ln(1) \cdot 1 = 0.$$

**Partielle Ableitungen erster Ordnung:**
$$f_x(x,y) = \frac{\cos x}{1 + \sin x + y} e^{y^2} \quad \Rightarrow \quad f_x(0,0) = \frac{1}{1} \cdot 1 = 1.$$
$$f_y(x,y) = \frac{1}{1 + \sin x + y} e^{y^2} + \ln(1 + \sin x + y) \cdot 2y e^{y^2} \quad \Rightarrow \quad f_y(0,0) = \frac{1}{1} \cdot 1 + 0 = 1.$$

**Partielle Ableitungen zweiter Ordnung:**
$$f_{xx}(x,y) = \frac{\partial}{\partial x}\left( \frac{\cos x}{1 + \sin x + y} e^{y^2} \right) = e^{y^2} \left( \frac{-\sin x(1 + \sin x + y) - \cos^2 x}{(1 + \sin x + y)^2} \right).$$
Einsetzen von $(0,0)$ liefert:
$$f_{xx}(0,0) = 1 \cdot \frac{0 - 1}{1} = -1.$$

$$f_{xy}(x,y) = \frac{\partial}{\partial y}\left( \frac{\cos x}{1 + \sin x + y} e^{y^2} \right) = \cos x \left( \frac{-e^{y^2}}{(1 + \sin x + y)^2} + \frac{2y e^{y^2}}{1 + \sin x + y} \right).$$
Einsetzen von $(0,0)$ liefert:
$$f_{xy}(0,0) = 1 \cdot (-1 + 0) = -1.$$

$$f_{yy}(x,y) = \frac{\partial}{\partial y}\left( \frac{e^{y^2}}{1 + \sin x + y} + 2y e^{y^2} \ln(1 + \sin x + y) \right).$$
Für den ersten Term gilt an der Stelle $(0,0)$:
$$\frac{\partial}{\partial y}\left( \frac{e^{y^2}}{1 + \sin x + y} \right)\bigg|_{(0,0)} = \frac{2y e^{y^2}(1 + \sin x + y) - e^{y^2}}{(1 + \sin x + y)^2}\bigg|_{(0,0)} = -1.$$
Für den zweiten Term $g(x,y) = 2y e^{y^2} \ln(1 + \sin x + y)$ sind alle Ableitungen bei $(0,0)$ null, da $\ln(1)=0$ und der Faktor $y$ (bzw. $y^2$) vor den Logarithmen verschwindet. Somit:
$$f_{yy}(0,0) = -1 + 0 = -1.$$

---

### Ergebnis: Hesse-Matrix

Die Hesse-Matrix von $f$ an der Stelle $(0,0)$ ist gegeben durch:
$$H_f(0,0) = \begin{pmatrix} f_{xx}(0,0) & f_{xy}(0,0) \\ f_{yx}(0,0) & f_{yy}(0,0) \end{pmatrix} = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}.$$

---

### Ergebnis: Zweites Taylorpolynom

Das zweite Taylorpolynom von $f$ bei $(0,0)$ ist definiert als:
$$T_2(x,y) = f(0,0) + f_x(0,0)x + f_y(0,0)y + \frac{1}{2}\left( f_{xx}(0,0)x^2 + 2f_{xy}(0,0)xy + f_{yy}(0,0)y^2 \right).$$
Einsetzen der berechneten Werte ergibt:
$$T_2(x,y) = 0 + 1\cdot x + 1\cdot y + \frac{1}{2}\left( (-1)x^2 + 2(-1)xy + (-1)y^2 \right) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2.$$

**Zusammenfassung:**
$$H_f(0,0) = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}, \quad T_2(x,y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2.$$