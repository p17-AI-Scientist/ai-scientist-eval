

Zur Bestimmung des dritten Taylorpolynoms von $f(x, y) = e^{\sin(x) + y^2}$ bei $(0, 0)$ nutzen wir die bekannten Taylorreihen der elementaren Funktionen. 

Das Taylorpolynom $T_3(x, y)$ ist die Polynomannäherung von $f$ bis zum Gesamtpgrad 3. Wir entwickeln die Funktion schrittweise.

**Schritt 1: Entwicklung des Exponenten**
Zuerst entwickeln wir den Exponenten $u(x, y) = \sin(x) + y^2$ um den Nullpunkt. Die Maclaurin-Reihe für $\sin(x)$ lautet:
$$\sin(x) = x - \frac{x^3}{6} + O(x^5)$$
Somit gilt für den Exponenten bis zum Gesamtpgrad 3:
$$u(x, y) = x + y^2 - \frac{x^3}{6} + O(\|(x,y)\|^4)$$

**Schritt 2: Entwicklung der Exponentialfunktion**
Die Exponentialfunktion hat die Entwicklung $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + O(u^4)$. Wir setzen nun $u(x,y)$ ein und sammeln alle Terme mit einem Gesamtpgrad $k \le 3$. 

Berechnen wir die Potenzen von $u$ bis zum relevanten Grad:
1. **Lineare und quadratische Terme in $u$:**
   $$u = x + y^2 - \frac{x^3}{6} + \dots$$
2. **Quadrat von $u$:**
   $$u^2 = \left(x + y^2 - \frac{x^3}{6} + \dots\right)^2 = x^2 + 2xy^2 + \text{Terme mit Grad } \ge 4$$
   *(Da wir nur bis Grad 3 gehen, können wir $-\frac{x^3}{6}$ und höhere Potenzen von $y$ in der Multiplikation vernachlässigen.)*
3. **Kubik von $u$:**
   $$u^3 = \left(x + y^2 - \dots\right)^3 = x^3 + \text{Terme mit Grad } \ge 4$$

**Schritt 3: Zusammenfassen und Ergebnis**
Setzen wir dies in die Reihe für $e^u$ ein:
$$
\begin{aligned}
f(x, y) &= 1 + \left(x + y^2 - \frac{x^3}{6}\right) + \frac{1}{2}\left(x^2 + 2xy^2\right) + \frac{1}{6}\left(x^3\right) + O(\|(x,y)\|^4) \\
&= 1 + x + y^2 - \frac{1}{6}x^3 + \frac{1}{2}x^2 + xy^2 + \frac{1}{6}x^3 + O(\|(x,y)\|^4)
\end{aligned}
$$
Die kubischen $x^3$-Terme heben sich weg ($-\frac{1}{6}x^3 + \frac{1}{6}x^3 = 0$). 

Die verbleibenden Terme bis zum Gesamtpgrad 3 bilden das dritte Taylorpolynom:
$$T_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2$$

***

*(Optional zur Kontrolle durch partielle Ableitungen an der Stelle $(0,0)$:)*
$f(0,0)=1$, $f_x=1$, $f_y=0$
$f_{xx}=1$, $f_{xy}=0$, $f_{yy}=2$
$f_{xxx}=0$, $f_{xxy}=0$, $f_{xyy}=2$, $f_{yyy}=0$
Einsetzen in die Taylorsche Formel $T_3(x,y) = \sum \frac{1}{k!} D^k f(0,0)(x,y)^k$ bestätigt exakt das obige Ergebnis.

**Endergebnis:**
$$T_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2$$