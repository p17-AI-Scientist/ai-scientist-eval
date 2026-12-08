

Wir entscheiden über die Art der kritischen Punkte anhand der Hesseschen Matrix und des Zweiten-Ableitungs-Tests.

Aus Aufgabe A2 ist die Hessesche Matrix von $f$ gegeben durch:
$$
H_f(x,y) = \begin{pmatrix} 
-\sin(x)\cos(y) & -\cos(x)\sin(y) \\ 
-\cos(x)\sin(y) & -\sin(x)\cos(y) 
\end{pmatrix}.
$$

Die Determinante der Hesseschen Matrix (oft als Diskriminante $D$ bezeichnet) berechnet sich zu:
$$
D(x,y) = \det(H_f(x,y)) = \left(-\sin(x)\cos(y)\right)^2 - \left(-\cos(x)\sin(y)\right)^2 = \sin^2(x)\cos^2(y) - \cos^2(x)\sin^2(y).
$$

Wir wenden nun die folgenden Kriterien auf die in Aufgabe A3 bestimmten kritischen Punkte an:
\begin{itemize}
    \item Ist $D(x,y) > 0$ und $f_{xx}(x,y) > 0$, so liegt ein lokales Minimum vor.
    \item Ist $D(x,y) > 0$ und $f_{xx}(x,y) < 0$, so liegt ein lokales Maximum vor.
    \item Ist $D(x,y) < 0$, so liegt ein Sattelpunkt vor.
\end{itemize}

Wir untersuchen die vier Punkte einzeln:

**1. Kritischer Punkt $P_1 = (\frac{\pi}{2}, 0)$**
Für $x = \frac{\pi}{2}$ und $y = 0$ gilt: $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -1 \cdot 1 = -1, \quad f_{yy} = -1 \cdot 1 = -1, \quad f_{xy} = -0 \cdot 0 = 0. $$
Die Determinante beträgt $D = (-1)(-1) - 0^2 = 1$.
Da $D > 0$ und $f_{xx} < 0$, liegt hier ein **lokales Maximum** vor.

**2. Kritischer Punkt $P_2 = (-\frac{\pi}{2}, 0)$**
Für $x = -\frac{\pi}{2}$ und $y = 0$ gilt: $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$ und $\sin(0)=0, \cos(0)=1$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -(-1) \cdot 1 = 1, \quad f_{yy} = 1, \quad f_{xy} = 0. $$
Die Determinante beträgt $D = (1)(1) - 0 = 1$.
Da $D > 0$ und $f_{xx} > 0$, liegt hier ein **lokales Minimum** vor.

**3. Kritischer Punkt $P_3 = (0, \frac{\pi}{2})$**
Für $x = 0$ und $y = \frac{\pi}{2}$ gilt: $\sin(0)=0, \cos(0)=1$ und $\sin(\frac{\pi}{2})=1, \cos(\frac{\pi}{2})=0$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -0 \cdot 0 = 0, \quad f_{yy} = 0, \quad f_{xy} = -1 \cdot 1 = -1. $$
Die Determinante beträgt $D = 0 \cdot 0 - (-1)^2 = -1$.
Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

**4. Kritischer Punkt $P_4 = (0, -\frac{\pi}{2})$**
Für $x = 0$ und $y = -\frac{\pi}{2}$ gilt: $\sin(0)=0, \cos(0)=1$ und $\sin(-\frac{\pi}{2})=-1, \cos(-\frac{\pi}{2})=0$.
Die Einträge der Hesseschen Matrix sind:
$$ f_{xx} = -0 \cdot 0 = 0, \quad f_{yy} = 0, \quad f_{xy} = -1 \cdot (-1) = 1. $$
Die Determinante beträgt $D = 0 \cdot 0 - 1^2 = -1$.
Da $D < 0$, liegt hier ein **Sattelpunkt** vor.

**Ergebnis:**
\begin{itemize}
    \item $(\frac{\pi}{2}, 0)$: Lokales Maximum
    \item $(-\frac{\pi}{2}, 0)$: Lokales Minimum
    \item $(0, \frac{\pi}{2})$: Sattelpunkt
    \item $(0, -\frac{\pi}{2})$: Sattelpunkt
\end{itemize}