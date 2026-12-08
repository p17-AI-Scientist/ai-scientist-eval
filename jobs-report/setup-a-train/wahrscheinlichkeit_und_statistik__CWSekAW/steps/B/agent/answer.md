Für \(Y\sim \mathrm{Exp}(\lambda)\) mit \(\lambda=-\log(0.95)\) gilt
\[
\mathbb{P}(Y>t)=e^{-\lambda t}\qquad (t\ge 0).
\]
Gesucht ist die bedingte Wahrscheinlichkeit
\[
\mathbb{P}(Y>30\mid Y>20)
=\frac{\mathbb{P}(Y>30)}{\mathbb{P}(Y>20)}.
\]
Mit der Exponentialverteilung folgt
\[
\mathbb{P}(Y>30\mid Y>20)
=\frac{e^{-30\lambda}}{e^{-20\lambda}}
=e^{-10\lambda}.
\]
Da \(\lambda=-\log(0.95)\), ergibt sich
\[
e^{-10\lambda}
=e^{10\log(0.95)}
=0.95^{10}.
\]
Numerisch ist
\[
0.95^{10}\approx 0.598736939.
\]
Also beträgt die gesuchte Wahrscheinlichkeit
\[
\boxed{\mathbb{P}(Y>30\mid Y>20)=0.95^{10}\approx 0.5987}
\]
bzw. etwa \(59.87\%\).

Dies entspricht der Gedächtnislosigkeit der Exponentialverteilung: Unter der Bedingung, dass die Sonde bereits \(20\) Minuten überlebt hat, ist die Wahrscheinlichkeit, noch weitere \(10\) Minuten zu überleben, dieselbe wie die Wahrscheinlichkeit, von Anfang an mindestens \(10\) Minuten zu überleben.
