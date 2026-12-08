Der \(p\)-Wert ist das kleinste Signifikanzniveau, bei dem \(H_0\) noch verworfen wird. Da die Alternativhypothese einseitig \(p>\frac16\) ist und große Werte von
\[
S=\sum_{i=1}^{10}X_i
\]
für \(H_A\) sprechen, gilt mit dem beobachteten Wert \(S_{\mathrm{obs}}=4\):
\[
p\text{-Wert}
= P_{H_0}(S\ge S_{\mathrm{obs}})
= P_{H_0}(S\ge 4).
\]
Unter \(H_0\) ist \(S\sim \mathrm{Bin}(10,\frac16)\). Aus Tabelle 1 folgt
\[
P_{H_0}(S\le 3)=0.930,
\]
also
\[
p\text{-Wert}
=1-P_{H_0}(S\le 3)
=1-0.930
=0.070.
\]
Exakt ergibt sich
\[
p\text{-Wert}
=\sum_{k=4}^{10}\binom{10}{k}\left(\frac16\right)^k\left(\frac56\right)^{10-k}
=\frac{4\,216\,176}{60\,466\,176}
\approx 0.06973.
\]
Gerundet gemäß Tabelle beträgt der \(p\)-Wert also
\[
\boxed{p\text{-Wert}\approx 0.070 \;(=7.0\%).}
\]
Die Nullhypothese wird somit erst ab einem Signifikanzniveau von ungefähr \(7.0\%\) verworfen.
