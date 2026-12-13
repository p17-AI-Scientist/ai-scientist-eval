**Problem 6 – A1 (2 Punkte)**  

\[
f(x,y)=e^{\sin x + y^{2}},\qquad (x,y)\in\mathbb R^{2}.
\]

Wir bestimmen das Taylor‑Polynom 3. Ordnung von \(f\) an der Stelle \((0,0)\), also die Summe aller Terme bis zum Gesamtniveau \(3\).

---

### 1.  Vorbereitung: Reihenentwicklungen

\[
\sin x = x-\frac{x^{3}}{6}+O(x^{5}),\qquad 
e^{z}=1+z+\frac{z^{2}}{2}+\frac{z^{3}}{6}+O(z^{4}).
\]

Setze  

\[
u(x,y)=\sin x + y^{2}= \underbrace{x}_{\text{deg. 1}}
          + \underbrace{y^{2}}_{\text{deg. 2}}
          -\frac{x^{3}}{6}+O\bigl(\|(x,y)\|^{4}\bigr).
\]

Wir benötigen \(u\) nur bis zu Gesamtniveau 3.

---

### 2.  Berechnung von \(e^{u}\) bis Grad 3  

\[
e^{u}=1+u+\frac{u^{2}}{2}+\frac{u^{3}}{6}+O\bigl(\|(x,y)\|^{4}\bigr).
\]

Schreiben wir \(u=a+b+c\) mit  

\[
a=x \;( \deg=1),\qquad b=y^{2}\;(\deg=2),\qquad 
c=-\frac{x^{3}}{6}\;(\deg=3).
\]

#### 2.1  Quadratterm  

\[
u^{2}=(a+b+c)^{2}=a^{2}+2ab+b^{2}+2ac+2bc+c^{2}.
\]

Nur Terme bis Gesamtniveau 3 bleiben erhalten:

\[
a^{2}=x^{2},\qquad 2ab=2xy^{2}.
\]

Somit  

\[
\frac{u^{2}}{2}= \frac{x^{2}}{2}+xy^{2}+(\text{Termine ≥ 4}).
\]

#### 2.2  Kubikterm  

\[
u^{3}=(a+b+c)^{3}=a^{3}+3a^{2}b+3ab^{2}+b^{3}+ \dots
\]

Alle Terme außer \(a^{3}=x^{3}\) haben Grad ≥ 4, also  

\[
\frac{u^{3}}{6}= \frac{x^{3}}{6}+(\text{Termine ≥ 4}).
\]

#### 2.3  Zusammenfassung  

\[
\begin{aligned}
e^{u}&=1+\bigl(x+y^{2}-\tfrac{x^{3}}{6}\bigr)
      +\Bigl(\tfrac{x^{2}}{2}+xy^{2}\Bigr)
      +\frac{x^{3}}{6}+O(\|(x,y)\|^{4})\\[2mm]
     &=1+x+y^{2}+\frac{x^{2}}{2}+xy^{2}
       \underbrace{\Bigl(-\frac{x^{3}}{6}+\frac{x^{3}}{6}\Bigr)}_{=0}
       +O(\|(x,y)\|^{4}).
\end{aligned}
\]

Die Grade‑3‑Terme aus \(u\) und \(\frac{u^{3}}{6}\) heben sich gegenseitig auf; übrig bleibt nur der gemischte Term \(xy^{2}\).

---

### 3.  Das dritte Taylor‑Polynom

\[
\boxed{\,T_{3}(x,y)=1\;+\;x\;+\;\frac{x^{2}}{2}\;+\;y^{2}\;+\;x\,y^{2}\,}
\]

Dieses Polynom besitzt sämtliche Monome von Gesamtniveau \(\le 3\) und stimmt mit den partiellen Ableitungen von \(f\) bis zur dritten Ordnung in \((0,0)\) überein. ∎
