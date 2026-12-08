Wegen der Gedächtnislosigkeit der Exponentialverteilung gilt
\[
\mathbb{P}(Y>30\mid Y>20)=\mathbb{P}(Y>10).
\]
Alternativ direkt mit der Definition der bedingten Wahrscheinlichkeit:
\[
\mathbb{P}(Y>30\mid Y>20)
=\frac{\mathbb{P}(Y>30)}{\mathbb{P}(Y>20)}
=\frac{e^{-30\lambda}}{e^{-20\lambda}}
=e^{-10\lambda}.
\]
Mit \(\lambda=-\log(0.95)\) folgt
\[
e^{-10\lambda}
=e^{-10(-\log(0.95))}
=e^{10\log(0.95)}
=0.95^{10}.
\]
Somit ist die gesuchte Wahrscheinlichkeit
\[
\mathbb{P}(Y>30\mid Y>20)=0.95^{10}\approx 0.5987,
\]
also ungefähr \(59.87\%\).
