```markdown
Sei
\[
g(t)=\bigl(-t,\; \sqrt{\ln(t^2+4)+\sin t}\bigr)
=(g_1(t),g_2(t)).
\]
Setze zur Abkürzung
\[
h(t):=\ln(t^2+4)+\sin t.
\]
Wegen \(\ln(t^2+4)\ge \ln 4\) und \(\sin t\ge -1\) ist
\[
h(t)\ge \ln 4-1>0,
\]
also ist \(g\) auf ganz \(\mathbb R\) differenzierbar.

Die Jacobimatrix von \(g\) ist
\[
J_g(t)=
\begin{pmatrix}
g_1'(t)\\[2mm]
g_2'(t)
\end{pmatrix}
=
\begin{pmatrix}
-1\\[2mm]
\dfrac{h'(t)}{2\sqrt{h(t)}}
\end{pmatrix},
\]
wobei
\[
h'(t)=\frac{2t}{t^2+4}+\cos t.
\]
Nach A2 ist
\[
J_f(x,y)=
\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}.
\]
Für \((x,y)=g(t)=(-t,\sqrt{h(t)})\) gilt
\[
\sin x+y^2=\sin(-t)+h(t)
=-\sin t+\ln(t^2+4)+\sin t
=\ln(t^2+4),
\]
also
\[
e^{\sin x+y^2}=e^{\ln(t^2+4)}=t^2+4.
\]
Damit wird
\[
J_f(g(t))
=
\begin{pmatrix}
(t^2+4)\cos t & 2\sqrt{h(t)}\,(t^2+4)
\end{pmatrix}.
\]
Also ist
\[
\begin{aligned}
J_f(g(t))\cdot J_g(t)
&=
\begin{pmatrix}
(t^2+4)\cos t & 2\sqrt{h(t)}\,(t^2+4)
\end{pmatrix}
\begin{pmatrix}
-1\\[2mm]
\dfrac{h'(t)}{2\sqrt{h(t)}}
\end{pmatrix}\\
&=-(t^2+4)\cos t
+(t^2+4)h'(t)\\
&=(t^2+4)\bigl(h'(t)-\cos t\bigr)\\
&=(t^2+4)\left(\frac{2t}{t^2+4}+\cos t-\cos t\right)\\
&=2t.
\end{aligned}
\]
Somit gilt für alle \(t\in\mathbb R\)
\[
\boxed{
J_f(g(t))\cdot J_g(t)=(2t).
}
\]
```
