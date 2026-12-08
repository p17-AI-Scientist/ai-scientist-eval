Sei
\[
S(u):=P[Y>u],\qquad u\ge 0.
\]
Da \(Y\) eine stetige Dichte \(f\) auf \(\mathbb R_+\) besitzt, gilt
\[
S(u)=\int_u^\infty f(x)\,dx,\qquad S(0)=1,
\]
und \(S\) ist stetig sowie für \(u>0\) differenzierbar mit \(S'(u)=-f(u)\). Insbesondere ist \(S\) nichtnegativ und monoton fallend.

### Hinrichtung

Sei \(Y\sim \mathrm{Exp}(p)\) mit \(p>0\). Dann ist
\[
f(x)=p e^{-px},\qquad x\ge 0,
\]
und somit
\[
S(u)=P[Y>u]=e^{-pu}.
\]
Für \(s,t\ge 0\) gilt \(S(t)>0\), und daher
\[
P[Y>s+t\mid Y>t]
=\frac{P[Y>s+t]}{P[Y>t]}
=\frac{S(s+t)}{S(t)}
=\frac{e^{-p(s+t)}}{e^{-pt}}
=e^{-ps}
=S(s)
=P[Y>s].
\]
Damit ist die Gedächtnislosigkeit gezeigt.

### Rückrichtung

Nun gelte umgekehrt
\[
P[Y>s]=P[Y>s+t\mid Y>t]
\]
für alle \(s,t\ge 0\). Für \(S(t)>0\) bedeutet dies
\[
S(s)S(t)=S(s+t). \tag{1}
\]

Zuerst zeigen wir \(S(t)>0\) für alle \(t\ge 0\). Angenommen, es gäbe ein endliches
\[
\tau:=\inf\{u\ge 0:S(u)=0\}.
\]
Dann ist \(S(u)>0\) für alle \(u<\tau\). Wähle \(t=s=\tau/2\). Wegen (1) folgt
\[
S(\tau)=S(\tau/2+\tau/2)=S(\tau/2)^2>0,
\]
im Widerspruch zu \(S(\tau)=0\). Also ist \(S(t)>0\) für alle \(t\ge 0\).

Damit gilt (1) für alle \(s,t\ge 0\). Differenzieren wir (1) bezüglich \(s\) und setzen anschliessend \(s=0\), so erhalten wir
\[
S'(t)=S'(0)S(t),\qquad t\ge 0.
\]
Setze \(p:=-S'(0)\). Da \(S\) monoton fallend ist, gilt \(p\ge 0\). Wäre \(p=0\), so folgte \(S'(t)=0\) für alle \(t\), also \(S\equiv 1\), was wegen
\[
S(t)=\int_t^\infty f(x)\,dx\to 0\qquad (t\to\infty)
\]
unmöglich ist. Also ist \(p>0\), und es gilt die Differentialgleichung
\[
S'(t)=-pS(t),\qquad S(0)=1.
\]
Deren eindeutige Lösung ist
\[
S(t)=e^{-pt}.
\]
Folglich ist
\[
F(t)=P[Y\le t]=1-e^{-pt},\qquad t\ge 0,
\]
und die zugehörige Dichte ist
\[
f(t)=p e^{-pt},\qquad t\ge 0.
\]
Somit gilt \(Y\sim \mathrm{Exp}(p)\).

Damit ist insgesamt gezeigt:
\[
Y\sim \mathrm{Exp}(p)
\quad\Longleftrightarrow\quad
P[Y>s]=P[Y>s+t\mid Y>t]
\quad\text{für alle }s,t\ge 0.
\]

\[
\boxed{\text{Die Äquivalenz ist bewiesen.}}
\]
