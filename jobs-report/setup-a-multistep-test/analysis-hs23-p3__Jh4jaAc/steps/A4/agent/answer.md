**Answer to Problem 3 – Question A4**  
*(Klassifikation der kritischen Punkte von* \(f(x,y)=\sin x\,\cos y\) *auf* \((-3,3)\times(-3,3)\))*  

---

### 1.  Vorbemerkungen  

Für einen kritischen Punkt \((x_{0},y_{0})\) (also \(\nabla f(x_{0},y_{0})=\mathbf 0\)) benutzen wir den **zweiten‑Ableitungstest**:

\[
D(x_{0},y_{0})\;:=\;f_{xx}(x_{0},y_{0})\,f_{yy}(x_{0},y_{0})-
\bigl(f_{xy}(x_{0},y_{0})\bigr)^{2}.
\]

* \(D>0\) und \(f_{xx}>0\)  ⇒ lokales Minimum.  
* \(D>0\) und \(f_{xx}<0\)  ⇒ lokales Maximum.  
* \(D<0\)                  ⇒ Sattelpunkt.  
* \(D=0\)       – Test ist unbestimmt (tritt hier nicht auf).

Aus Teil A2 ist die Hessische Matrix

\[
H_f(x,y)=
\begin{pmatrix}
f_{xx} & f_{xy}\\[4pt]
f_{yx} & f_{yy}
\end{pmatrix}
=
\begin{pmatrix}
-\sin x\,\cos y & -\cos x\,\sin y\\[4pt]
-\cos x\,\sin y & -\sin x\,\cos y
\end{pmatrix},
\]
wobei \(f_{yx}=f_{xy}\) wegen der Stetigkeit aller zweiten Ableitungen.

Die vier kritischen Punkte (aus Teil A3) lauten

\[
P_{1}= \Bigl(\frac{\pi}{2},\,0\Bigr),\qquad
P_{2}= \Bigl(-\frac{\pi}{2},\,0\Bigr),\qquad
P_{3}= \Bigl(0,\,\frac{\pi}{2}\Bigr),\qquad
P_{4}= \Bigl(0,\,-\frac{\pi}{2}\Bigr).
\]

Wir berechnen für jedes \(P_{k}\) die Einträge von \(H_f\), danach \(D\) und das Vorzeichen von \(f_{xx}\).

---

### 2.  Berechnungen und Klassifikation  

| Punkt \(P_k\) | \(\sin x\) | \(\cos x\) | \(\sin y\) | \(\cos y\) | \(f_{xx}= -\sin x\cos y\) | \(f_{yy}= -\sin x\cos y\) | \(f_{xy}= -\cos x\sin y\) | \(D = f_{xx}f_{yy}-f_{xy}^{2}\) | Ergebnis |
|---|---|---|---|---|---|---|---|---|---|
| \(P_{1}=(\frac{\pi}{2},0)\) | \(1\) | \(0\) | \(0\) | \(1\) | \(-1\) | \(-1\) | \(0\) | \( (-1)(-1)-0 = 1>0\) | **Maximum** (weil \(f_{xx}<0\)) |
| \(P_{2}=(-\frac{\pi}{2},0)\) | \(-1\) | \(0\) | \(0\) | \(1\) | \(+1\) | \(+1\) | \(0\) | \( (1)(1)-0 = 1>0\) | **Minimum** (weil \(f_{xx}>0\)) |
| \(P_{3}=(0,\frac{\pi}{2})\) | \(0\) | \(1\) | \(1\) | \(0\) | \(0\) | \(0\) | \(-1\) | \(0\cdot0-(-1)^{2}= -1 <0\) | **Sattelpunkt** |
| \(P_{4}=(0,-\frac{\pi}{2})\) | \(0\) | \(1\) | \(-1\) | \(0\) | \(0\) | \(0\) | \(+1\) | \(0\cdot0-(1)^{2}= -1 <0\) | **Sattelpunkt** |

---

### 3.  Fazit  

| Kritischer Punkt | Art des Punktes |
|------------------|-----------------|
| \(\displaystyle\bigl(\tfrac{\pi}{2},0\bigr)\) | lokales **Maximum** |
| \(\displaystyle\bigl(-\tfrac{\pi}{2},0\bigr)\) | lokales **Minimum** |
| \(\displaystyle\bigl(0,\tfrac{\pi}{2}\bigr)\) | **Sattelpunkt** |
| \(\displaystyle\bigl(0,-\tfrac{\pi}{2}\bigr)\) | **Sattelpunkt** |

Damit sind alle kritischen Punkte vollständig klassifiziert. ∎
