Die Tangentialebene an den Graphen von \(f\) im Punkt \((x_0,y_0)\) ist genau dann horizontal, wenn beide partiellen Ableitungen dort verschwinden, also
\[
f_x(x_0,y_0)=0,\qquad f_y(x_0,y_0)=0.
\]
Denn die Tangentialebene hat die Gleichung
\[
z=f(x_0,y_0)+f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0),
\]
und sie ist genau dann eine horizontale Ebene \(z=\text{konstant}\), wenn die linearen Terme fehlen.

Aus A2 gilt
\[
f_x(x,y)=e^{\sin x+y^2}\cos x,\qquad
f_y(x,y)=2y\,e^{\sin x+y^2}.
\]
Da \(e^{\sin x+y^2}>0\) für alle \((x,y)\in\mathbb R^2\), folgt
\[
f_x(x_0,y_0)=0
\iff \cos x_0=0,
\]
und
\[
f_y(x_0,y_0)=0
\iff 2y_0=0
\iff y_0=0.
\]
Also ist
\[
\cos x_0=0,\qquad y_0=0.
\]
Somit sind genau die Punkte
\[
\boxed{(x_0,y_0)=\left(\frac{\pi}{2}+k\pi,\,0\right),\quad k\in\mathbb Z,}
\]
diejenigen, an denen die Tangentialebene des Graphen von \(f\) horizontal ist.

Die zugehörige horizontale Tangentialebene ist jeweils
\[
z=f\left(\frac{\pi}{2}+k\pi,0\right)
= e^{\sin(\frac{\pi}{2}+k\pi)}
= e^{(-1)^k}.
\]
Also gilt für gerades \(k\) die Ebene \(z=e\), für ungerades \(k\) die Ebene \(z=e^{-1}\).
