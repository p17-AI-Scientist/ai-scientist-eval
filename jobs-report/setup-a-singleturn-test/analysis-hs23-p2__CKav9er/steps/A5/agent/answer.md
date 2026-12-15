**Solution to Question A5**

We have to evaluate  

\[
I=\int_{U}\frac{1}{x^{2}+y^{2}+z^{2}}\;dx\,dy\,dz,
\qquad 
U=\{(x,y,z)\in\mathbb{R}^{3}\mid 1\le x^{2}+y^{2}+z^{2}\le 2\}.
\]

The set \(U\) is the region between two concentric spheres centred at the origin: the inner sphere of radius \(r_{1}=1\) and the outer sphere of radius \(r_{2}=\sqrt{2}\).  
Because both the domain and the integrand are radially symmetric, the natural choice is **spherical coordinates**

\[
\begin{cases}
x = r\sin\theta\cos\varphi,\\[2pt]
y = r\sin\theta\sin\varphi,\\[2pt]
z = r\cos\theta,
\end{cases}
\qquad 
r\ge 0,\;\; \theta\in[0,\pi],\;\; \varphi\in[0,2\pi).
\]

In these coordinates  

\[
x^{2}+y^{2}+z^{2}=r^{2},
\qquad 
dx\,dy\,dz = r^{2}\sin\theta\;dr\,d\theta\,d\varphi
\]
(the Jacobian of the transformation is \(r^{2}\sin\theta\)).

---

### Transforming the integral

Insert the expressions for the integrand and the volume element:

\[
\frac{1}{x^{2}+y^{2}+z^{2}}\,dx\,dy\,dz
=
\frac{1}{r^{2}}\; r^{2}\sin\theta\;dr\,d\theta\,d\varphi
=
\sin\theta\;dr\,d\theta\,d\varphi .
\]

Hence  

\[
I = \int_{r=1}^{\sqrt{2}}
      \int_{\theta=0}^{\pi}
      \int_{\varphi=0}^{2\pi}
      \sin\theta\;d\varphi\,d\theta\,dr .
\]

---

### Computing the iterated integral

The three integrations separate:

\[
\begin{aligned}
I &= \left(\int_{1}^{\sqrt{2}}dr\right)
     \left(\int_{0}^{\pi}\sin\theta\,d\theta\right)
     \left(\int_{0}^{2\pi}d\varphi\right) \\[4pt]
  &= (\sqrt{2}-1)\;\bigl[-\cos\theta\bigr]_{0}^{\pi}\;(2\pi)\\[4pt]
  &= (\sqrt{2}-1)\;( -\cos\pi + \cos0 )\;(2\pi)\\[4pt]
  &= (\sqrt{2}-1)\;( -(-1)+1 )\;(2\pi)\\[4pt]
  &= (\sqrt{2}-1)\;(2)\;(2\pi)\\[4pt]
  &= 4\pi\,(\sqrt{2}-1).
\end{aligned}
\]

---

### Result

\[
\boxed{\displaystyle 
\int_{U}\frac{1}{x^{2}+y^{2}+z^{2}}\,dx\,dy\,dz
= 4\pi\bigl(\sqrt{2}-1\bigr)}.
\]

The computation is rigorous: the change of variables is a diffeomorphism on the region \(U\), the Jacobian determinant is correctly applied, and the resulting iterated integrals are elementary. ∎
