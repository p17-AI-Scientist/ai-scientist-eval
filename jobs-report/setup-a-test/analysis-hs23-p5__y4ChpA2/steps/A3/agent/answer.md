Für \(x>0\) ist die Gleichung
\[
y'(x)+\frac{1}{x}y(x)=\sin x
\]
linear. Ein integrierender Faktor ist
\[
\mu(x)=\exp\left(\int \frac{1}{x}\,dx\right)=x.
\]
Damit gilt
\[
(xy)'(x)=x y'(x)+y(x)=x\sin x.
\]
Integration liefert
\[
xy(x)=\int x\sin x\,dx.
\]
Partielle Integration ergibt
\[
\int x\sin x\,dx=-x\cos x+\sin x.
\]
Also ist
\[
xy(x)=-x\cos x+\sin x+C
\]
mit einer Konstante \(C\in\mathbb R\), und folglich
\[
\boxed{y(x)=-\cos x+\frac{\sin x}{x}+\frac{C}{x},\qquad C\in\mathbb R.}
\]
Durch Einsetzen bestätigt man, dass jede dieser Funktionen die Differentialgleichung auf \((0,\infty)\) löst. Da die lineare Differentialgleichung erster Ordnung mit stetigem Koeffizienten \(1/x\) auf \((0,\infty)\) eindeutig lösbar ist, sind dies alle Lösungen.

Nun zur Beschränktheit. Für \(x\to\infty\) gilt
\[
-\cos x \text{ ist beschränkt},\qquad \frac{\sin x}{x}\to 0,\qquad \frac{C}{x}\to 0.
\]
Für \(x\to 0^+\) gilt jedoch
\[
\frac{\sin x}{x}\to 1,\qquad -\cos x\to -1,
\]
und
\[
\frac{C}{x}
\]
ist genau dann beschränkt in der Nähe von \(0\), wenn \(C=0\). Ist \(C\neq 0\), so ist \(y\) wegen des Terms \(C/x\) in der Nähe von \(0\) unbeschränkt.

Für \(C=0\) ist
\[
y(x)=-\cos x+\frac{\sin x}{x}.
\]
Wegen \(|\cos x|\le 1\) und \(\left|\frac{\sin x}{x}\right|\le 1\) für \(x>0\) folgt
\[
|y(x)|\le 2.
\]
Also ist diese Lösung beschränkt.

Somit ist genau die Lösung
\[
\boxed{y(x)=-\cos x+\frac{\sin x}{x}}
\]
beschränkt, d. h. die Lösung mit \(C=0\). Alle anderen Lösungen sind unbeschränkt.
