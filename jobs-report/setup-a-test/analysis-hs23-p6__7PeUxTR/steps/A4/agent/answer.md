Sei
\[
g(t)=\bigl(-t,\ \sqrt{\ln(t^2+4)+\sin t}\bigr)
=(x(t),y(t)),
\]
wobei
\[
x(t)=-t,\qquad y(t)=\sqrt{A(t)},\qquad A(t)=\ln(t^2+4)+\sin t.
\]
Wegen
\[
A(t)\ge \ln 4-1>0
\]
ist \(g\) auf ganz \(\mathbb R\) differenzierbar.

Für \(f(x,y)=e^{\sin x+y^2}\) gilt nach A2
\[
J_f(x,y)
=
\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}.
\]
Weiter ist
\[
J_g(t)
=
\begin{pmatrix}
x'(t)\\[2pt]
y'(t)
\end{pmatrix}
=
\begin{pmatrix}
-1\\[4pt]
\dfrac{A'(t)}{2\sqrt{A(t)}}
\end{pmatrix},
\]
denn
\[
A'(t)=\frac{2t}{t^2+4}+\cos t.
\]

Setzt man \(x(t)=-t\) und \(y(t)=\sqrt{A(t)}\), so gilt
\[
y(t)^2=A(t)=\ln(t^2+4)+\sin t,
\]
und daher
\[
\sin x(t)+y(t)^2
=
\sin(-t)+\ln(t^2+4)+\sin t
=
\ln(t^2+4).
\]
Somit ist
\[
e^{\sin x(t)+y(t)^2}=e^{\ln(t^2+4)}=t^2+4.
\]

Damit ergibt sich
\[
\begin{aligned}
J_f(g(t))\cdot J_g(t)
&=
\begin{pmatrix}
e^{\sin x(t)+y(t)^2}\cos x(t) &
2y(t)e^{\sin x(t)+y(t)^2}
\end{pmatrix}
\begin{pmatrix}
-1\\[4pt]
\dfrac{A'(t)}{2y(t)}
\end{pmatrix}\\
&=
-(t^2+4)\cos(-t)
+
2y(t)(t^2+4)\frac{A'(t)}{2y(t)}\\
&=
-(t^2+4)\cos t
+
(t^2+4)\left(\frac{2t}{t^2+4}+\cos t\right)\\
&=
-(t^2+4)\cos t
+
2t
+
(t^2+4)\cos t\\
&=2t.
\end{aligned}
\]

Also ist
\[
\boxed{
J_f(g(t))\cdot J_g(t)
=
\begin{pmatrix}2t\end{pmatrix}
\qquad \text{für alle }t\in\mathbb R.
}
\]

Als Kontrolle gilt direkt
\[
f(g(t))=e^{\ln(t^2+4)}=t^2+4,
\]
also nach der Kettenregel
\[
J_f(g(t))\cdot J_g(t)=\frac{d}{dt}(t^2+4)=2t.
\]
