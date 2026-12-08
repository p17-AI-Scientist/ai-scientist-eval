Der beobachtete Wert der Teststatistik aus Teil A ist
\[
T_{\mathrm{obs}}=\sum_{i=1}^{10}x_i=4.
\]
Da die Nullhypothese \(H_0:\theta=\frac16\) zugunsten von \(H_A:\theta>\frac16\) für grosse Werte von \(T\) verworfen wird, ist der P-Wert
\[
p
=
P_{H_0}(T\ge T_{\mathrm{obs}})
=
P_{H_0}(T\ge 4).
\]
Unter \(H_0\) gilt
\[
T\sim \mathrm{Bin}\left(10,\frac16\right).
\]
Mit Tabelle 1 erhält man
\[
P_{H_0}(T\le 3)=0.930,
\]
also
\[
p
=
1-P_{H_0}(T\le 3)
\approx
1-0.930
=
0.070.
\]
Exakt gilt
\[
p
=
1-\sum_{k=0}^{3}\binom{10}{k}\left(\frac16\right)^k\left(\frac56\right)^{10-k}
=
\frac{4216176}{60466176}
\approx
0.0697.
\]
Das kleinste Signifikanzniveau, bei welchem \(H_0\) verworfen wird, ist daher
\[
\boxed{p\approx 0.070 \ approx 7.0\%}
\]
(genauer \(p\approx 0.0697\)). Für jedes Niveau \(\alpha\ge p\) wird \(H_0\) verworfen, für jedes \(\alpha<p\) wird \(H_0\) nicht verworfen.
