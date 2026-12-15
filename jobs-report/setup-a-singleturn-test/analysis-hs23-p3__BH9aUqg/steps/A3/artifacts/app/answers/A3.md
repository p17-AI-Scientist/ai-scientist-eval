**Kritische Punkte von**  

\[
f(x,y)=\sin x \,\cos y ,\qquad (x,y)\in (-3,3)\times(-3,3)
\]

---

Ein Punkt \((x_0,y_0)\) im Inneren des Definitionsbereiches ist **kritisch**, wenn der Gradient von \(f\) an diesem Punkt verschwindet:

\[
\nabla f(x_0,y_0)=\bigl(\partial_x f(x_0,y_0),\;\partial_y f(x_0,y_0)\bigr)=\mathbf 0 .
\]

Aus Aufgabe A2 (Gradient) erhalten wir

\[
\partial_x f(x,y)=\cos x\;\cos y ,\qquad 
\partial_y f(x,y)=-\sin x\;\sin y .
\]

Damit muss gelten  

\[
\cos x\;\cos y =0 ,\qquad -\sin x\;\sin y =0 .
\tag{1}
\]

---

### 1.   Auflösung von \((1)\)

Die Gleichungen (1) können nur erfüllt sein, wenn jeweils **mindestens einer** der Faktoren jedes Produkts Null ist.

* **Fall 1:** \(\displaystyle \cos x =0\).

  Dann ist \(x = \frac{\pi}{2}+k\pi\).  
  Im Intervall \((-3,3)\) liefert das \(x=\pm\frac{\pi}{2}\).

  Da \(\sin x =\pm 1\neq 0\), muss aus der zweiten Gleichung \(-\sin x\sin y=0\) folgen, dass \(\sin y =0\).  
  Also \(y = k\pi\). Im Intervall \((-3,3)\) bleibt nur \(y=0\) (die Werte \(\pm\pi\) liegen außerhalb, weil das Intervall offen ist).

  **Kritische Punkte aus Fall 1:** \(\displaystyle\bigl(\tfrac{\pi}{2},0\bigr),\;\bigl(-\tfrac{\pi}{2},0\bigr).\)

* **Fall 2:** \(\displaystyle \cos y =0\).

  Analog erhalten wir \(y=\pm\frac{\pi}{2}\).  
  Nun ist \(\sin y=\pm 1\neq0\); deshalb verlangt \(-\sin x\sin y=0\) \(\sin x=0\).  
  Das liefert \(x=k\pi\); im Intervall \((-3,3)\) bleibt nur \(x=0\).

  **Kritische Punkte aus Fall 2:** \(\displaystyle (0,\tfrac{\pi}{2}),\;(0,-\tfrac{\pi}{2}).\)

* **Fall 3:** \(\cos x =0\) **und** \(\cos y =0\) zugleich.  
  Dann ist \(-\sin x\sin y = -(\pm 1)(\pm 1) = -1\neq 0\); diese Kombination liefert also keinen kritischen Punkt.

* **Fall 4:** \(\sin x =0\) **und** \(\sin y =0\) zugleich.  
  Dann ist \(\cos x\cos y = (\pm 1)(\pm 1)=\pm 1\neq 0\); auch diese Kombination ist unmöglich.

Damit gibt es keine weiteren Möglichkeiten.

---

### 2.   Ergebnis

Die Menge aller kritischen Punkte von \(f\) im offenen Rechteck \((-3,3)\times(-3,3)\) ist

\[
\boxed{
\left\{\,\Bigl(\tfrac{\pi}{2},0\Bigr),\; \Bigl(-\tfrac{\pi}{2},0\Bigr),\;
(0,\tfrac{\pi}{2}),\; (0,-\tfrac{\pi}{2})\,\right\}} .
\]

Jeder dieser Punkte erfüllt \(\nabla f=0\) und liegt eindeutig im zulässigen Definitionsbereich. Keine weiteren Punkte des Bereichs können die Bedingungen (1) erfüllen; daher ist die obige Liste vollständig.
