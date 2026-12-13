**A4 – Fläche von \(A\cap B\)**  

\[
A=\{(x,y)\in\mathbb R^{2}\mid xy\le 1\},\qquad 
B=[0,e]\times[-e,e]\;(e>0).
\]

Wir bestimmen die Menge \(A\cap B\) und integrieren anschließend über ihr Gebiet.

--------------------------------------------------------------------

### 1.  Beschreibung von \(A\cap B\)

Für ein festes \(x\in[0,e]\) gilt wegen \(x\ge 0\)

\[
xy\le 1\iff 
\begin{cases}
y\le \dfrac{1}{x}, & y\ge 0,\\[4pt]
\text{(automatisch erfüllt)}, & y<0 .
\end{cases}
\]

Da das Rechteck \(B\) die \(y\)-Koordinate auf \([-e,e]\) beschränkt, erhalten wir für jedes
\(x\) die zulässige \(y\)-Spanne

\[
y\in\bigl[-e,\;\min\{e,\;1/x\}\bigr].
\]

Die Grenze \(\min\{e,1/x\}\) ändert sich dort, wo \(1/x=e\), also bei  

\[
x=\frac{1}{e}.
\]

Daraus folgt die Zerlegung in zwei x‑Intervalle:

* **Fall I** \(0\le x\le\frac{1}{e}\):  \(1/x\ge e\) ⇒ \(\min\{e,1/x\}=e\).  
  \[
  y\in[-e,e]\qquad\text{(volle Höhe des Rechtecks)}.
  \]

* **Fall II** \(\frac{1}{e}\le x\le e\):  \(1/x\le e\) ⇒ \(\min\{e,1/x\}=1/x\).  
  \[
  y\in[-e,\,1/x]\qquad\text{(obere Grenze durch die Hyperbel)}.
  \]

Damit ist die Schnittmenge \(A\cap B\) durch die Mengenbeschreibung

\[
A\cap B=
\Bigl\{(x,y)\mid 0\le x\le \tfrac{1}{e},\;-e\le y\le e\Bigr\}
\;\cup\;
\Bigl\{(x,y)\mid \tfrac{1}{e}\le x\le e,\;-e\le y\le \tfrac{1}{x}\Bigr\}.
\]

--------------------------------------------------------------------

### 2.  Flächenberechnung (Fubini)

Die Fläche ist das Integral über die jeweiligen Höhen:

\[
\begin{aligned}
\operatorname{area}(A\cap B)
&= \int_{0}^{1/e} \bigl(e-(-e)\bigr)\,dx
   +\int_{1/e}^{e}\Bigl(\frac{1}{x}-(-e)\Bigr)dx \\[4pt]
&= \int_{0}^{1/e} 2e\,dx
   +\int_{1/e}^{e}\Bigl(\frac{1}{x}+e\Bigr)dx .
\end{aligned}
\]

#### Erstes Integral (volle Höhe)

\[
\int_{0}^{1/e}2e\,dx = 2e\Bigl[\;x\;\Bigr]_{0}^{1/e}=2e\cdot\frac{1}{e}=2 .
\]

#### Zweites Integral (beschränkt durch die Hyperbel)

\[
\begin{aligned}
\int_{1/e}^{e}\Bigl(\frac{1}{x}+e\Bigr)dx
&= \Bigl[\ln x\Bigr]_{1/e}^{e}
   + e\Bigl[x\Bigr]_{1/e}^{e} \\
&= \bigl(\ln e-\ln(1/e)\bigr) + e\bigl(e- \tfrac{1}{e}\bigr)\\[2pt]
&= (1-(-1)) + \bigl(e^{2}-1\bigr) \\
&= 2 + e^{2} - 1 = e^{2}+1 .
\end{aligned}
\]

#### Gesamte Fläche

\[
\operatorname{area}(A\cap B)= 2 + (e^{2}+1)= e^{2}+3 .
\]

--------------------------------------------------------------------

## Ergebnis

\[
\boxed{\displaystyle \operatorname{area}\bigl(A\cap B\bigr)=e^{2}+3 }.
\]

Die Berechnung beruht ausschließlich auf der genauen Zerlegung des Schnittgebietes
und dem direkten Anwenden des Fubini‑Satzes.  