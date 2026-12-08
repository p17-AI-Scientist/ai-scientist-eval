Wegen der Gedächtnislosigkeit der Exponentialverteilung gilt für \(s,t\ge 0\)
\[
\mathbb{P}(Y>s+t\mid Y>s)
=\frac{\mathbb{P}(Y>s+t)}{\mathbb{P}(Y>s)}
=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}
=e^{-\lambda t}.
\]
Mit \(s=20\), \(t=10\) und \(\lambda=-\log(0.95)\) folgt
\[
\mathbb{P}(Y>30\mid Y>20)
=e^{-10\lambda}
=e^{10\log(0.95)}
=0.95^{10}.
\]
Numerisch ist
\[
0.95^{10}\approx 0.5987369392.
\]
Die gesuchte Wahrscheinlichkeit beträgt daher
\[
\boxed{0.95^{10}\approx 59.87\%}.
\]
