

# Lösung zu Aufgabe A2

Gegeben ist die Funktion $f(x, y) = \ln(1 + \sin(x) + y) \cdot e^{y^2}$. Wir bestimmen das zweite Taylorpolynom und die Hessische Matrix an der Stelle $(0, 0)$.

### 1. Wert der Funktion an $(0, 0)$
$$ f(0, 0) = \ln(1 + 0 + 0) \cdot e^0 = 0 \cdot 1 = 0 $$

### 2. Erste Ableitungen
$$ f_x(x, y) = \frac{\cos(x)}{1 + \sin(x) + y} e^{y^2} \quad \implies \quad f_x(0, 0) = \frac{1}{1} \cdot 1 = 1 $$
$$ f_y(x, y) = \frac{1}{1 + \sin(x) + y} e^{y^2} + \ln(1 + \sin(x) + y) \cdot 2y e^{y^2} \quad \implies \quad f_y(0, 0) = 1 \cdot 1 + 0 = 1 $$

### 3. Zweite Ableitungen an $(0, 0)$
Für $f_{xx}$ leiten wir $f_x$ nach $x$ ab (Quotientenregel/Kettenregel):
$$ f_{xx}(x, y) = \frac{-\sin(x)(1 + \sin(x) + y) - \cos^2(x)}{(1 + \sin(x) + y)^2} e^{y^2} $$
$$ \implies f_{xx}(0, 0) = \frac{0 - 1}{1} \cdot 1 = -1 $$

Für $f_{xy}$ leiten wir $f_x$ nach $y$ ab:
$$ f_{xy}(x, y) = \cos(x) \left( \frac{-1}{(1 + \sin(x) + y)^2} e^{y^2} + \frac{2y}{1 + \sin(x) + y} e^{y^2} \right) $$
$$ \implies f_{xy}(0, 0) = 1 \cdot (-1 + 0) = -1 $$

Für $f_{yy}$ leiten wir $f_y$ nach $y$ ab. Der Term $2y \ln(1+\sin x+y)e^{y^2}$ verschwindet bei der Ableitung an $(0,0)$, da er eine因子 $\ln(\dots)$ enthält, die an der Stelle $0$ ist, und die Ableitung nach $y$ nur einen Faktor $2\ln(\dots)$留下, der ebenfalls $0$ ist. Es bleibt die Ableitung des ersten Terms:
$$ \frac{\partial}{\partial y} \left( \frac{e^{y^2}}{1 + \sin(x) + y} \right) \bigg|_{(0,0)} = \frac{2y(1+\sin x+y)e^{y^2} - e^{y^2}}{(1+\sin x+y)^2} \bigg|_{(0,0)} = -1 $$
$$ \implies f_{yy}(0, 0) = -1 $$

### 4. Zweites Taylorpolynom
Das zweite Taylorpolynom um $(0,0)$ ist definiert als:
$$ T_2(x, y) = f(0,0) + f_x(0,0)x + f_y(0,0)y + \frac{1}{2} \left( f_{xx}(0,0)x^2 + 2f_{xy}(0,0)xy + f_{yy}(0,0)y^2 \right) $$
Einsetzen der berechneten Koeffizienten:
$$ T_2(x, y) = 0 + x + y + \frac{1}{2} (-x^2 - 2xy - y^2) $$
$$ T_2(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2 $$

### 5. Hessische Matrix
Die Hessische Matrix setzt sich aus den zweiten partiellen Ableitungen zusammen (Schwartz'scher Satz garantiert $f_{xy}=f_{yx}$):
$$ H_f(0, 0) = \begin{pmatrix} f_{xx}(0,0) & f_{xy}(0,0) \\ f_{yx}(0,0) & f_{yy}(0,0) \end{pmatrix} = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix} $$

---
**Antwort:**
**Zweites Taylorpolynom:** 
$$ T_2(x, y) = x + y - \frac{1}{2}x^2 - xy - \frac{1}{2}y^2 $$

**Hessische Matrix an der Stelle $(0, 0)$:** 
$$ H_f(0, 0) = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix} $$