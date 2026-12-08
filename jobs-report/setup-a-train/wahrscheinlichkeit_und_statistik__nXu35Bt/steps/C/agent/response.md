

Die bedingte Wahrscheinlichkeitsdichtefunktion von $L$ gegeben $M$ ist definiert als das Verhältnis der gemeinsamen Dichte zur Randdichte der gegebenen Variable:

$$f_{L|M}(u|v) = \frac{f_{L,M}(u,v)}{f_M(v)}.$$

Wir verwenden die Ergebnisse aus den vorherigen Teilaufgaben:
1. Aus Teilaufgabe B ist die gemeinsame Dichte gegeben durch $f_{L,M}(u,v) = 6(v-u)$ für $0 \le u \le v \le 1$.
2. Aus Teilaufgabe A ist die Randdichte von $M$ gegeben durch $f_M(v) = 3v^2$ für $0 \le v \le 1$.

Für $v \in (0, 1]$ setzen wir diese Terme ein und vereinfachen:

$$f_{L|M}(u|v) = \frac{6(v-u)}{3v^2} = \frac{2(v-u)}{v^2}.$$

Die gemeinsame Dichte ist nur für $u \le v$ ungleich null, daher gilt auch für die bedingte Dichte die Einschränkung $0 \le u \le v$. Für $v=0$ ist die Dichte aufgrund der Division durch null nicht definiert, dies ist jedoch ein Ereignis der Wahrscheinlichkeit 0.

Zusammengefasst lautet die bedingte Wahrscheinlichkeitsdichte:

$$
f_{L|M}(u|v) = \begin{cases}
\frac{2(v-u)}{v^2} & \text{für } 0 \le u \le v, \\
0 & \text{sonst}.
\end{cases}
$$