**Gradient und Hesse‑Matrix von**  
\[
f\colon (-3,3)\times(-3,3)\to\mathbb R,\qquad f(x,y)=\sin x\;\cos y .
\]

---

### 1. Gradient \(\nabla f\)

Der Gradient ist der Vektor der ersten partiellen Ableitungen:

\[
\nabla f(x,y)=\begin{pmatrix}
\displaystyle\frac{\partial f}{\partial x}(x,y)\\[6pt]
\displaystyle\frac{\partial f}{\partial y}(x,y)
\end{pmatrix}.
\]

Die Ableitungen werden mit der Ketten‑ und Produktregel berechnet.

* **Partielle Ableitung nach \(x\):**  
  \[
  \frac{\partial f}{\partial x}(x,y)=\frac{\partial}{\partial x}\bigl(\sin x\cos y\bigr)
  =\cos x\;\cos y,
  \]
  weil \(\cos y\) als Konstante in Bezug auf \(x\) behandelt wird.

* **Partielle Ableitung nach \(y\):**  
  \[
  \frac{\partial f}{\partial y}(x,y)=\frac{\partial}{\partial y}\bigl(\sin x\cos y\bigr)
  =\sin x\;(-\sin y)=-\sin x\sin y,
  \]
  da \(\sin x\) als Konstante in Bezug auf \(y\) gilt.

Damit lautet der Gradient für jedes \((x,y)\in(-3,3)^2\):

\[
\boxed{\displaystyle 
\nabla f(x,y)=\begin{pmatrix}
\cos x\,\cos y\\[4pt]
-\sin x\,\sin y
\end{pmatrix}}.
\]

---

### 2. Hesse‑Matrix \(H_f\)

Die Hesse‑Matrix ist die quadratische Matrix aller zweiten partiellen Ableitungen:

\[
H_f(x,y)=\begin{pmatrix}
\displaystyle\frac{\partial^2 f}{\partial x^2} &
\displaystyle\frac{\partial^2 f}{\partial x\,\partial y}\\[8pt]
\displaystyle\frac{\partial^2 f}{\partial y\,\partial x} &
\displaystyle\frac{\partial^2 f}{\partial y^2}
\end{pmatrix}.
\]

Wir differenzieren die zuvor gefundenen ersten Ableitungen erneut.

* **Zweite Ableitung nach \(x\):**  
  \[
  \frac{\partial^2 f}{\partial x^2}(x,y)=\frac{\partial}{\partial x}
  \bigl(\cos x\,\cos y\bigr)= -\sin x\,\cos y .
  \]

* **Zweite Ableitung nach \(y\):**  
  \[
  \frac{\partial^2 f}{\partial y^2}(x,y)=\frac{\partial}{\partial y}
  \bigl(-\sin x\,\sin y\bigr)= -\sin x\,\cos y .
  \]

* **Gemischte Ableitung \(\partial^2 f/\partial x\partial y\):**  
  \[
  \frac{\partial^2 f}{\partial x\,\partial y}(x,y)=\frac{\partial}{\partial y}
  \bigl(\cos x\,\cos y\bigr)= -\cos x\,\sin y .
  \]

* **Gemischte Ableitung \(\partial^2 f/\partial y\partial x\):**  
  \[
  \frac{\partial^2 f}{\partial y\,\partial x}(x,y)=\frac{\partial}{\partial x}
  \bigl(-\sin x\,\sin y\bigr)= -\cos x\,\sin y .
  \]

Die gemischten Ableitungen sind wegen der Stetigkeit aller partiellen Ableitungen (Clairaut‑Satz) identisch.

Damit erhalten wir die Hesse‑Matrix:

\[
\boxed{\displaystyle 
H_f(x,y)=\begin{pmatrix}
-\sin x\,\cos y & -\cos x\,\sin y\\[6pt]
-\cos x\,\sin y & -\sin x\,\cos y
\end{pmatrix}}.
\]

---

### 3. Hinweis zur Gültigkeit

Der Definitionsbereich \((-3,3)\times(-3,3)\) ist offen, und die Funktionen \(\sin\) und \(\cos\) besitzen auf \(\mathbb R\) beliebig oft existierende und stetige Ableitungen. Durch Anwendung von Ketten‑ und Produktregel ist jede partielle Ableitung jeder Ordnung auf dem gesamten Definitionsbereich definiert und stetig. Deshalb ist \(f\) tatsächlich eine \(C^{\infty}\)-Funktion, und die oben berechneten Ableitungen gelten überall in \((-3,3)^2\).

--- 

*Antwort verfasst im Markdown‑Format für die Datei **/app/answers/A2.md**.*
