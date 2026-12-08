Sei
\[
S(t):=\mathbb{P}(Y>t),\qquad t\ge 0,
\]
die Überlebensfunktion. Da \(Y\) eine stetige Dichte besitzt, ist \(S\) stetig, nichtnegativ und nichtinwachsend, und es gilt \(S(0)=1\).

## 1. Richtung: \(Y\sim \mathrm{Exp}(p)\Rightarrow\) Gedächtnislosigkeit

Ist \(Y\sim \mathrm{Exp}(p)\) mit Rate \(p>0\), so gilt
\[
S(t)=\mathbb{P}(Y>t)=e^{-pt},\qquad t\ge 0.
\]
Für \(s,t\ge 0\) folgt
\[
\mathbb{P}(Y>s+t\mid Y>t)
= \frac{\mathbb{P}(Y>s+t)}{\mathbb{P}(Y>t)}
= \frac{e^{-p(s+t)}}{e^{-pt}}
= e^{-ps}
= \mathbb{P}(Y>s).
\]
Also gilt
\[
\mathbb{P}(Y>s)=\mathbb{P}(Y>s+t\mid Y>t)
\]
für alle \(s,t\ge 0\).

## 2. Richtung: Gedächtnislosigkeit \(\Rightarrow Y\sim \mathrm{Exp}(p)\)

Nun gelte umgekehrt
\[
\mathbb{P}(Y>s)=\mathbb{P}(Y>s+t\mid Y>t)
\qquad\text{für alle }s,t\ge 0.
\]
Zunächst zeigen wir, dass \(S(t)>0\) für alle \(t\ge 0\) gilt. Angenommen, es gäbe ein \(t_0\) mit \(S(t_0)=0\). Sei
\[
T:=\inf\{t\ge 0:S(t)=0\}.
\]
Wegen \(S(0)=1\) und der Stetigkeit von \(S\) gilt dann \(T>0\), \(S(T)=0\) und \(S(t)>0\) für alle \(t<T\). Wähle \(s,t>0\) mit \(s+t=T\). Dann ist \(S(t)>0\), und aus der Gedächtnislosigkeit folgt
\[
S(s)S(t)=S(s+t)=S(T)=0.
\]
Da aber \(S(s)>0\) und \(S(t)>0\), ist \(S(s)S(t)>0\), ein Widerspruch. Also ist \(S(t)>0\) für alle \(t\ge 0\).

Damit können wir die Gedächtnislosigkeit als
\[
S(s)=\frac{S(s+t)}{S(t)}
\]
schreiben, also
\[
S(s+t)=S(s)S(t)
\qquad\text{für alle }s,t\ge 0.
\]
Definiere
\[
g(t):=\log S(t),\qquad t\ge 0.
\]
Dann ist \(g\) stetig und erfüllt
\[
g(s+t)=g(s)+g(t)
\qquad\text{für alle }s,t\ge 0.
\]
Die stetigen Lösungen der Cauchyschen Funktionalgleichung sind linear, also
\[
g(t)=ct
\]
für eine Konstante \(c\in\mathbb{R}\). Wegen \(S(t)\le 1\) gilt \(c\le 0\). Setze \(p:=-c\ge 0\). Dann ist
\[
S(t)=e^{-pt}.
\]
Da \(Y\) endlich ist, gilt \(S(t)\to 0\) für \(t\to\infty\), also muss \(p>0\) sein. Somit ist
\[
\mathbb{P}(Y>t)=e^{-pt},\qquad t\ge 0.
\]
Das ist genau die Überlebensfunktion der Exponentialverteilung mit Rate \(p\). Wegen der stetigen Dichte ist die Verteilung durch ihre Überlebensfunktion eindeutig bestimmt, und \(Y\) hat die Dichte
\[
f_Y(t)=p e^{-pt},\qquad t\ge 0,
\]
also \(Y\sim \mathrm{Exp}(p)\).

Damit ist gezeigt:
\[
\boxed{\;Y\sim \mathrm{Exp}(p)
\iff
\mathbb{P}(Y>s)=\mathbb{P}(Y>s+t\mid Y>t)
\quad\text{für alle }s,t\ge 0.\;}
\]
