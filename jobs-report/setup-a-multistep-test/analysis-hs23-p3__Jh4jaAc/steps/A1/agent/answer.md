**Answer to Problem 3 – Question A1**

---

### Warum ist \(f(x,y)=\sin(x)\cos(y)\) eine \(C^{\infty}\)-Funktion?

1. **Grundlegende Beobachtung**  
   Die Funktionen  
   \[
   \sin : \mathbb{R}\to\mathbb{R}, \qquad 
   \cos : \mathbb{R}\to\mathbb{R}
   \]
   sind klassisch als unendlich oft differenzierbar (also \(C^{\infty}\)) auf ganz \(\mathbb{R}\) bekannt. Ihre Ableitungen sind wiederum wieder Sinus‑ oder Kosinus‑Funktionen, wodurch die Unendlichkeit der Differenzierbarkeit unmittelbar folgt.

2. **Einzelne Variablen**  
   Betrachte die beiden Ein‑Variablen‑Funktionen  
   \[
   g_1(x)=\sin(x),\qquad g_2(y)=\cos(y).
   \]
   Für jedes \(k\in\mathbb{N}\) existieren stetige Ableitungen \(g_1^{(k)}\) bzw. \(g_2^{(k)}\) (z. B. \(g_1^{(k)}(x)=\sin\bigl(x+\tfrac{k\pi}{2}\bigr)\), \(g_2^{(k)}(y)=\cos\bigl(y+\tfrac{k\pi}{2}\bigr)\)). Somit sind \(g_1\) und \(g_2\) \(C^{\infty}\) auf \(\mathbb{R}\).

3. **Produktregel für mehrere Variablen**  
   Das Produkt zweier \(C^{\infty}\)-Funktionen ist wieder \(C^{\infty}\). Formal:  
   - Sei \(h_1 : U\subset\mathbb{R}^n\to\mathbb{R}\) und \(h_2 : U\subset\mathbb{R}^n\to\mathbb{R}\) beide \(C^{\infty}\).  
   - Dann ist die Punktweise‑Multiplikation \(h(x)=h_1(x)\,h_2(x)\) ebenfalls \(C^{\infty}\), weil mittels der mehrdimensionalen Leibniz‑Formel jede partielle Ableitung beliebiger Ordnung als endliche Summe von Produkten von Ableitungen von \(h_1\) und \(h_2\) geschrieben werden kann; alle beteiligten Terme sind stetig.

4. **Anwendung auf \(f\)**  
   Definiere die Abbildungen  
   \[
   \tilde g_1 : (-3,3)\times(-3,3)\to\mathbb{R},\quad \tilde g_1(x,y)=\sin(x),
   \]
   \[
   \tilde g_2 : (-3,3)\times(-3,3)\to\mathbb{R},\quad \tilde g_2(x,y)=\cos(y).
   \]
   Jede dieser Funktionen ist nur von einer Variablen abhängig; sie sind also exakt die vorherigen \(g_1\) bzw. \(g_2\) zusammengesetzt mit der Projektion \((x,y)\mapsto x\) bzw. \((x,y)\mapsto y\). Projektionen sind lineare, damit \(C^{\infty}\)-Abbildungen, und die Komposition einer \(C^{\infty}\)-Funktion mit einer \(C^{\infty}\)-Abbildung bleibt \(C^{\infty}\). Folglich sind \(\tilde g_1\) und \(\tilde g_2\) ebenfalls \(C^{\infty}\) auf dem offenen Rechteck \((-3,3)\times(-3,3)\).

   Jetzt ist 
   \[
   f(x,y)=\tilde g_1(x,y)\,\tilde g_2(x,y).
   \]
   Da das Produkt zweier \(C^{\infty}\)-Funktionen wieder \(C^{\infty}\) ist, folgt unmittelbar, dass \(f\) selbst \(C^{\infty}\) ist.

5. **Offenheit des Definitionsbereiches**  
   Der Definitionsbereich \((-3,3)\times(-3,3)\) ist eine offene Teilmenge von \(\mathbb{R}^2\). Die Definition einer \(C^{\infty}\)-Funktion verlangt lediglich dass alle partiellen Ableitungen beliebiger Ordnung im Inneren des Definitionsbereiches existieren und stetig sind – beides ist hier erfüllt.

---

**Zusammenfassung:**  
\(\sin\) und \(\cos\) sind auf \(\mathbb{R}\) unendlich oft differenzierbar. Durch Komposition mit den linearen Projektionen \((x,y)\mapsto x\) bzw. \((x,y)\mapsto y\) erhalten wir \(C^{\infty}\)-Funktionen \(\tilde g_1,\tilde g_2\) auf dem offenen Rechteck. Das Produkt \(\tilde g_1\tilde g_2\) ist wiederum \(C^{\infty}\) (Leibniz‑Regel). Damit ist die gegebene Funktion  
\[
f(x,y)=\sin(x)\cos(y)
\]
auf \((-3,3)\times(-3,3)\) eine \(C^{\infty}\)-Funktion. ∎
