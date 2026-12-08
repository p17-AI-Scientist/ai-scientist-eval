

# Lösung zu Aufgabe A2

## 1. Berechnung der benötigten Ableitungen an der Stelle $(0,0)$

Gegeben ist $f(x, y) = \ln(1 + \sin(x) + y) \cdot e^{y^2}$.

**Nullter Ordnung:**
$$f(0,0) = \ln(1 + \sin(0) + 0) \cdot e^{0} = \ln(1) \cdot 1 = 0$$

**Erste partielle Ableitungen:**
$$f_x(x,y) = \frac{\partial}{\partial x}\left[\ln(1 + \sin x + y) \cdot e^{y^2}\right] = \frac{\cos x}{1 + \sin x + y} \, e^{y^2}$$
$$f_y(x,y) = \frac{\partial}{\partial y}\left[\ln(1 + \sin x + y) \cdot e^{y^2}\right] = \frac{1}{1 + \sin x + y} \, e^{y^2} + \ln(1 + \sin x + y) \cdot 2y \, e^{y^2}$$

Auswertung an der Stelle $(0,0)$:
$$f_x(0,0) = \frac{1}{1} \cdot 1 = 1$$
$$f_y(0,0) = \frac{1}{1} \cdot 1 + 0 \cdot 0 = 1$$

**Zweite partielle Ableitungen:**
Zur Berechnung von $f_{xx}$ nutzen wir die Produkt-/Quotientenregel:
$$f_{xx}(x,y) = \frac{\partial}{\partial x}\left(\frac{\cos x}{1 + \sin x + y} e^{y^2}\right) = e^{y^2} \cdot \frac{-\sin x(1+\sin x+y) - \cos x \cdot \cos x}{(1+\sin x+y)^2}$$
$$f_{xx}(0,0) = 1 \cdot \frac{0 - 1}{1^2} = -1$$

Für $f_{xy}$ (gemischte Ableitung):
$$f_{xy}(x,y) = \frac{\partial}{\partial y}\left(\frac{\cos x}{1 + \sin x + y} e^{y^2}\right) = \cos x \left[ \frac{-1}{(1+\sin x+y)^2} e^{y^2} + \frac{1}{1+\sin x+y} \cdot 2y e^{y^2} \right]$$
$$f_{xy}(0,0) = 1 \cdot \left[ -1 \cdot 1 + 0 \right] = -1$$

Für $f_{yy}$:
$$f_{yy}(x,y) = \frac{\partial}{\partial y}\left( \frac{e^{y^2}}{1+\sin x+y} + 2y e^{y^2} \ln(1+\sin x+y) \right)$$
Erster Term nach $y$ differenziert:
$$\frac{2y e^{y^2}(1+\sin x+y) - e^{y^2}}{(1+\sin x+y)^2} \xrightarrow{(0,0)} \frac{0 - 1}{1} = -1$$
Zweiter Term nach $y$ differenziert (Produktregel aus drei Faktoren):
$$\frac{\partial}{\partial y}\left( 2y e^{y^2} \ln(1+\sin x+y) \right) = 2e^{y^2}\ln(\dots) + 4y^2 e^{y^2}\ln(\dots) + 2y e^{y^2}\frac{1}{1+\sin x+y}$$
Alle Terme enthalten entweder $y$ oder $\ln(1)=0$, somit ist der Wert an $(0,0)$ gleich $0$.
$$f_{yy}(0,0) = -1 + 0 = -1$$

Zusammenfassung der Ableitungen an $(0,0)$:
$$f(0,0)=0,\quad f_x(0,0)=1,\quad f_y(0,0)=1,\quad f_{xx}(0,0)=-1,\quad f_{xy}(0,0)=-1,\quad f_{yy}(0,0)=-1$$

## 2. Die Hessische Matrix

Die Hessische Matrix $H_f(x,y)$ besteht aus den zweiten partiellen Ableitungen:
$$H_f(0,0) = \begin{pmatrix} f_{xx}(0,0) & f_{xy}(0,0) \\ f_{yx}(0,0) & f_{yy}(0,0) \end{pmatrix} = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}$$

## 3. Das zweite Taylorpolynom

Die allgemeine Form des zweiten Taylorpolynoms für eine Funktion $f:\mathbb{R}^2 \to \mathbb{R}$ an der Stelle $(0,0)$ lautet:
$$T_2(x,y) = f(0,0) + f_x(0,0)x + f_y(0,0)y + \frac{1}{2}\left( f_{xx}(0,0)x^2 + 2f_{xy}(0,0)xy + f_{yy}(0,0)y^2 \right)$$

Einsetzen der berechneten Werte:
$$T_2(x,y) = 0 + 1\cdot x + 1\cdot y + \frac{1}{2}\left( (-1)x^2 + 2(-1)xy + (-1)y^2 \right)$$
$$T_2(x,y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2$$

---
### Endergebnis

**Zweites Taylorpolynom:**
$$\boxed{T_2(x,y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2}$$

**Hessische Matrix:**
$$\boxed{H_f(0,0) = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}}$$