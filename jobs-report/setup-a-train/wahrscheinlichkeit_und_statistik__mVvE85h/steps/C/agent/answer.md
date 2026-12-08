Sei
\[
S(t):=\mathbb P(Y>t),\qquad t\ge 0.
\]
Da \(Y\) eine stetige Dichte auf \(\mathbb R_+\) besitzt, gilt \(S(0)=\mathbb P(Y>0)=1\), und \(S\) ist stetig und nichtincreasing.

Wir zeigen beide Richtungen.

### 1. Richtung: \(Y\sim \mathrm{Exp}(p)\Rightarrow\) Gedächtnislosigkeit

Ist \(Y\sim \mathrm{Exp}(p)\) mit \(p>0\), so gilt
\[
S(t)=\mathbb P(Y>t)=e^{-pt},\qquad t\ge 0.
\]
Für \(s,t\ge 0\) mit \(S(t)>0\) folgt
\[
\mathbb P(Y>s+t\mid Y>t)
=\frac{\mathbb P(Y>s+t)}{\mathbb P(Y>t)}
=\frac{e^{-p(s+t)}}{e^{-pt}}
=e^{-ps}
=\mathbb P(Y>s).
\]
Also gilt
\[
\mathbb P(Y>s)=\mathbb P(Y>s+t\mid Y>t)
\qquad\text{für alle }s,t\ge 0.
\]

### 2. Richtung: Gedächtnislosigkeit \(\Rightarrow Y\sim \mathrm{Exp}(p)\)

Nun gelte umgekehrt
\[
S(s)=\mathbb P(Y>s+t\mid Y>t)
\]
für alle \(s,t\ge 0\), wobei wir \(t\) mit \(S(t)>0\) betrachten. Wegen
\[
\mathbb P(Y>s+t\mid Y>t)=\frac{S(s+t)}{S(t)}
\]
erhalten wir die Funktionalgleichung
\[
S(s+t)=S(s)S(t)
\qquad\text{für alle }s,t\ge 0.
\]

Zunächst ist \(S(t)>0\) für alle \(t\ge 0\). Wäre nämlich \(S(t_0)=0\) für ein endliches \(t_0\), so wähle für beliebiges \(u>0\) ein \(t<t_0\) mit \(u+t>t_0\). Dann wäre \(S(u+t)=0\), also
\[
S(u)=\frac{S(u+t)}{S(t)}=0.
\]
Damit wäre \(S(u)=0\) für alle \(u>0\), was bedeutet, dass \(Y=0\) fast sicher gilt. Das widerspricht der Existenz einer stetigen Dichte. Also ist \(S(t)>0\) für alle \(t\ge 0\).

Definiere nun
\[
h(t):=\log S(t),\qquad t\ge 0.
\]
Dann ist \(h\) stetig, und aus \(S(s+t)=S(s)S(t)\) folgt
\[
h(s+t)=h(s)+h(t).
\]
Außerdem gilt \(h(0)=\log S(0)=\log 1=0\). Die stetigen Lösungen der Cauchy-Funktionalgleichung auf \(\mathbb R_+\) sind linear, also
\[
h(t)=ct
\]
für eine Konstante \(c\). Da \(S(t)\le 1\), ist \(h(t)\le 0\), also \(c\le 0\). Setze \(p:=-c\ge 0\). Dann gilt
\[
S(t)=e^{-pt}.
\]
Wäre \(p=0\), so wäre \(S(t)=1\) für alle \(t\ge 0\), also \(Y=0\) fast sicher, im Widerspruch zur Annahme einer stetigen Dichte. Somit ist \(p>0\).

Also gilt
\[
\mathbb P(Y>t)=S(t)=e^{-pt},\qquad t\ge 0.
\]
Damit ist
\[
F_Y(t)=\mathbb P(Y\le t)=1-e^{-pt},
\]
und die Dichte ist
\[
f_Y(t)=p e^{-pt},\qquad t\ge 0.
\]
Folglich ist
\[
Y\sim \mathrm{Exp}(p).
\]

Somit gilt insgesamt
\[
Y\sim \mathrm{Exp}(p)
\iff
\mathbb P(Y>s)=\mathbb P(Y>s+t\mid Y>t)
\quad\text{für alle }s,t\ge 0.
\]

\(\square\)
