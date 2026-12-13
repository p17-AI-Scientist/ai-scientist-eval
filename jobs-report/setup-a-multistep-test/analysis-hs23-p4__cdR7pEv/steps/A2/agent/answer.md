# Aufgabe A2 – Wahl von \(\lambda\) so dass \(H=F+\lambda G\) konservativ ist  

Das gegebene Vektorfeld  

\[
F(x,y,z)=\bigl(P,Q,R\bigr)
\]

hat bereits im Aufgabenteil A1 den **Curl**

\[
\operatorname{curl}F(x,y,z)=\bigl(3,\,0,\,0\bigr)\qquad\forall\;(x,y,z)\in\mathbb{R}^{3}.
\]

---

## 1.  Curl von \(G\)

\(G:\mathbb{R}^{3}\to\mathbb{R}^{3}\) sei definiert durch  

\[
G(x,y,z)=\bigl(0,\;z,\;0\bigr).
\]

Für ein Vektorfeld \(G=(P_G,Q_G,R_G)\) gilt  

\[
\operatorname{curl}G=
\Bigl(\frac{\partial R_G}{\partial y}-\frac{\partial Q_G}{\partial z},
      \frac{\partial P_G}{\partial z}-\frac{\partial R_G}{\partial x},
      \frac{\partial Q_G}{\partial x}-\frac{\partial P_G}{\partial y}\Bigr).
\]

Hier \(P_G=0,\;Q_G=z,\;R_G=0\). Damit  

\[
\begin{aligned}
(\operatorname{curl}G)_1 &= \frac{\partial 0}{\partial y}-\frac{\partial z}{\partial z}=0-1=-1,\\[4pt]
(\operatorname{curl}G)_2 &= \frac{\partial 0}{\partial z}-\frac{\partial 0}{\partial x}=0-0=0,\\[4pt]
(\operatorname{curl}G)_3 &= \frac{\partial z}{\partial x}-\frac{\partial 0}{\partial y}=0-0=0.
\end{aligned}
\]

Also  

\[
\boxed{\operatorname{curl}G(x,y,z)=\bigl(-1,\,0,\,0\bigr)}\qquad\forall\;(x,y,z).
\]

---

## 2.  Curl von \(H = F + \lambda G\)

Da der Curl linear ist, erhalten wir  

\[
\operatorname{curl}H
   =\operatorname{curl}F+\lambda\,\operatorname{curl}G
   =\bigl(3,0,0\bigr)+\lambda\bigl(-1,0,0\bigr)
   =\bigl(3-\lambda,\;0,\;0\bigr).
\]

---

## 3.  Bedingung für ein konservatives Feld  

\(\mathbb{R}^{3}\) ist einfach zusammenhängend. Für ein Vektorfeld auf einem einfach zusammenhängenden Gebiet gilt:

\[
H\ \text{konservativ} \;\Longleftrightarrow\; \operatorname{curl}H\equiv \mathbf 0 .
\]

Damit muss  

\[
3-\lambda = 0 \quad\Longrightarrow\quad \lambda = 3.
\]

---

## 4.  Ergebnis  

Der eindeutige Skalar, der das Feld \(H=F+\lambda G\) konservativ macht, ist  

\[
\boxed{\lambda = 3 }.
\]

Für dieses \(\lambda\) gilt  

\[
\operatorname{curl}H\equiv \mathbf 0,
\]

also existiert ein Skalarpotential \(\Phi\) mit \(\nabla\Phi = H\); das Feld \(H\) ist somit konservativ. ∎
