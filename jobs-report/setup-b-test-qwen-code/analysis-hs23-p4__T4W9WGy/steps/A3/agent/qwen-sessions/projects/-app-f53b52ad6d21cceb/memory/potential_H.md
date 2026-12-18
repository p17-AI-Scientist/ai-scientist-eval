---
name: potential_for_H
description: Ein Skalarpotential für das konservative Feld H ist \(g(x,y,z) = (x+3)yz + \log(z^{2}+1)\cos x\) (plus eine additive Konstante).
type: project
category: important_decision
keywords:
  - "potential g"
  - "scalar potential H"
  - "conservative field potential"
  - "(x+3)yz"
  - "log(z^2+1) cos x"
usage_scenarios:
  - "Berechnen von Linienintegralen für H"
  - "Verwendung des Potentials zur Energieanalyse"
  - "Ableitung des Potentials aus H"
---
Ein mögliches Skalarpotential für das Feld

$$H = F + 3\,G$$

ist

$$\boxed{\;g(x,y,z)= (x+3)\,y\,z\;+\;\log\bigl(z^{2}+1\bigr)\,\cos x\;},$$

bis auf eine additive Konstante.  Man prüft leicht nach, dass

* \(\partial_x g = yz - \log(z^2+1)\sin x = H_1\)
* \(\partial_y g = z(x+3) = H_2\)
* \(\partial_z g = xy + 3y + \dfrac{2z\cos x}{z^2+1} = H_3\).

Damit gilt \(\nabla g = H\) auf ganz \(\mathbb{R}^3\), also ist \(g\) ein korrektes Potential von \(H\).
