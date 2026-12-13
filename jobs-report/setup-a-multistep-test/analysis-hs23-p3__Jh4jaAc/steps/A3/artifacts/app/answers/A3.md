**Answer to Problem 3 – Question A3**  
*(kritische Punkte von* \(f(x,y)=\sin x\;\cos y\) *auf* \((-3,3)\times(-3,3)\))*  

---

### 1.  Definition kritischer Punkte  

Ein Punkt \((x_0,y_0)\) im Inneren des Definitionsbereiches ist kritisch, wenn der Gradient verschwindet:

\[
\nabla f(x_0,y_0)=\mathbf 0
\quad\Longleftrightarrow\quad
\begin{cases}
\partial_x f(x_0,y_0)=0,\\[4pt]
\partial_y f(x_0,y_0)=0 .
\end{cases}
\]

Aus Teil A2 ist  

\[
\partial_x f(x,y)=\cos x\,\cos y,\qquad
\partial_y f(x,y)=-\sin x\,\sin y .
\]

Damit benötigen wir die Gleichungen  

\[
\cos x\,\cos y=0,\qquad
\sin x\,\sin y=0 .\tag{1}
\]

---

### 2.  Lösung des Gleichungssystems (1)

\[
\cos x\,\cos y=0 \;\Longrightarrow\; \cos x=0\ \text{oder}\ \cos y=0 .
\]

\[
\sin x\,\sin y=0 \;\Longrightarrow\; \sin x=0\ \text{oder}\ \sin y=0 .
\]

Wir kombinieren die beiden Optionen und prüfen, welche Kombinationen gleichzeitig erfüllbar sind.

| Möglichkeit | Bedingung aus \(\cos\) | Bedingung aus \(\sin\) | Vereinbarkeit | Ergebnis (innerhalb \((-3,3)\)) |
|------------|------------------------|------------------------|---------------|--------------------------------|
| (a) \(\cos x=0\) und \(\sin y=0\) | \(x=\frac{\pi}{2}+k\pi\) | \(y=m\pi\) | immer kompatibel | \(x=\pm\frac{\pi}{2}\) (da \(|\frac{3\pi}{2}|>3\)), \(y=0\) |
| (b) \(\cos y=0\) und \(\sin x=0\) | \(y=\frac{\pi}{2}+k\pi\) | \(x=n\pi\) | immer kompatibel | \(y=\pm\frac{\pi}{2}\), \(x=0\) |
| (c) \(\cos x=0\) und \(\sin x=0\) | unmöglich (keine Zahl erfüllt beide) | — | – | — |
| (d) \(\cos y=0\) und \(\sin y=0\) | unmöglich | — | – | — |
| (e) \(\cos x=0\) und \(\cos y=0\) | ggf. beide, aber dann \(\sin x\neq0\) und \(\sin y\neq0\) → \(\sin x\sin y\neq0\) | widerspricht zweiter Gleichung | – | — |

Nur die Fälle (a) und (b) liefern zulässige Punkte.

* **Fall (a):**  
  \[
  x=\pm\frac{\pi}{2}\approx\pm1.5708\in(-3,3),\qquad y=0\in(-3,3).
  \]

* **Fall (b):**  
  \[
  x=0,\qquad y=\pm\frac{\pi}{2}\approx\pm1.5708\in(-3,3).
  \]

Alle anderen Kandidaten (z. B. \(x=\pi\) oder \(y=\pi\)) liegen außerhalb des offenen Rechtecks, weil \(\pi\approx3.1416>3\).

---

### 3.  Kritische Punkte

Damit gibt es exakt **vier** kritische Punkte im betrachteten Definitionsbereich:

\[
\boxed{
\begin{aligned}
&(x,y)=\bigl(\tfrac{\pi}{2},\,0\bigr),\\
&(x,y)=\bigl(-\tfrac{\pi}{2},\,0\bigr),\\
&(x,y)=\bigl(0,\,\tfrac{\pi}{2}\bigr),\\
&(x,y)=\bigl(0,\,-\tfrac{\pi}{2}\bigr).
\end{aligned}
}
\]

An jedem dieser Punkte gilt \(\nabla f= (0,0)^{\top}\); da sie im Inneren von \((-3,3)^2\) liegen, sind sie kritische Punkte von \(f\). ∎
