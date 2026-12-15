**Answer to Problem 3 – Question A1**  

---

### Warum ist \(f(x,y)=\sin x \;\cos y\) eine \(C^{\infty}\)-Funktion auf \((-3,3)\times(-3,3)\)?

1. **Elementare Grundlagen**  
   - Die Funktionen \(\sin :\mathbb{R}\to\mathbb{R}\) und \(\cos :\mathbb{R}\to\mathbb{R}\) sind klassische trigonometrische Funktionen.  
   - Beide sind unendlich oft differenzierbar auf ganz \(\mathbb{R}\); das heißt, für jedes \(k\in\mathbb{N}_0\) existieren die Ableitungen \(\sin^{(k)}\) bzw. \(\cos^{(k)}\) und sie sind wiederum stetig.  
   - Formal: \(\sin,\cos\in C^{\infty}(\mathbb{R})\).

2. **Komposition mit den Projektionen**  
   - Auf dem offenen Rechteck \(U:=(-3,3)\times(-3,3)\subset\mathbb{R}^{2}\) definieren wir die Projektionen  
     \[
     \pi_{1}:U\to\mathbb{R},\;(x,y)\mapsto x, \qquad 
     \pi_{2}:U\to\mathbb{R},\;(x,y)\mapsto y .
     \]
   - Die Projektionen \(\pi_{1}\) und \(\pi_{2}\) sind lineare Abbildungen und daher \(C^{\infty}\).

3. **Zusammensetzung**  
   - Die Funktionen \(\sin\circ\pi_{1}\) und \(\cos\circ\pi_{2}\) sind also ebenfalls \(C^{\infty}\) auf \(U\), weil die Komposition einer \(C^{\infty}\)-Funktion mit einer \(C^{\infty}\)-Funktion wieder \(C^{\infty}\) ist.

4. **Produktregel für glatte Funktionen**  
   - Sei \(g,h\in C^{\infty}(U)\). Dann ist das Punktweise‑Produkt \(g\cdot h\) ebenfalls in \(C^{\infty}(U)\). Der Grund ist, dass man die Ableitungen beliebiger Ordnung mit der mehrdimensionalen Leibniz‑Formel ausdrücken kann; jede auftretende Teilableitung ist ein Produkt von erst­en‑Ordnung‑Ableitungen von \(g\) bzw. \(h\), die alle stetig sind.  

5. **Anwendung auf \(f\)**  
   - Setze \(g(x,y)=\sin x = (\sin\circ \pi_{1})(x,y)\) und \(h(x,y)=\cos y = (\cos\circ \pi_{2})(x,y)\).  
   - Nach den Schritten 2–4 gilt: \(g\in C^{\infty}(U)\), \(h\in C^{\infty}(U)\) und somit \(f=g\cdot h\in C^{\infty}(U)\).

6. **Schlussfolgerung**  
   - Die Funktion \(f:U\to\mathbb{R},\;f(x,y)=\sin x\,\cos y\) ist auf dem gesamten Definitionsbereich \((-3,3)\times(-3,3)\) unendlich oft stetig differenzierbar, also \(f\in C^{\infty}(U)\).

\(\square\)
