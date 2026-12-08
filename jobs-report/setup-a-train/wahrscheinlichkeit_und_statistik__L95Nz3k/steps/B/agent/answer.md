# Lösung zu Question B

Getestet wird
\[
H_0:\theta=\frac16 \quad \text{gegen} \quad H_1:\theta>\frac16,
\]
wobei \(S=\sum_{i=1}^{10}X_i\) die Anzahl der Sechsen ist. Unter \(H_0\) gilt
\[
S\sim \mathrm{Bin}\left(10,\frac16\right).
\]
Der Test verwirft \(H_0\) für große Werte von \(S\). Der beobachtete Wert ist
\[
s_{\mathrm{obs}}=4.
\]
Der kleinste Signifikanzniveau-Wert, bei dem \(H_0\) verworfen wird, ist der \(p\)-Wert:
\[
p=P_{H_0}(S\ge s_{\mathrm{obs}})
=P_{H_0}(S\ge 4)
=1-P_{H_0}(S\le 3).
\]
Aus Tabelle 1 entnimmt man
\[
P_{H_0}(S\le 3)=0.930.
\]
Damit ist
\[
p=1-0.930=0.070.
\]

Der \(p\)-Wert beträgt also
\[
\boxed{p\approx 0.070=7.0\%}.
\]
Bei jedem Niveau \(\alpha\ge 0.070\) würde man \(H_0\) verwerfen, bei \(\alpha<0.070\) nicht.
