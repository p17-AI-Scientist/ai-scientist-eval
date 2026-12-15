**Answer to Question A2**

For a vector field \(H:\mathbb{R}^{3}\to\mathbb{R}^{3}\) the following are equivalent  

* \(H\) is conservative (i.e. there exists a scalar potential \(\Phi\) with \(H=\nabla\Phi\)),  
* \(\operatorname{curl} H\equiv \mathbf 0\) on the simply connected domain \(\mathbb{R}^{3}\).

Hence we look for \(\lambda\in\mathbb{R}\) such that  

\[
\operatorname{curl} H = \operatorname{curl}(F+\lambda G)=\mathbf 0 .
\]

---

### 1. Curl of \(F\)

\(F(x,y,z)=\bigl(F_{1},F_{2},F_{3}\bigr)\) with  

\[
\begin{aligned}
F_{1}&=yz-\log (z^{2}+1)\sin x,\\
F_{2}&=xz,\\
F_{3}&=xy+3y+\frac{2z\cos x}{z^{2}+1}.
\end{aligned}
\]

\[
\begin{aligned}
\operatorname{curl}F&=
\Bigl(\partial_{y}F_{3}-\partial_{z}F_{2},
\;\partial_{z}F_{1}-\partial_{x}F_{3},
\;\partial_{x}F_{2}-\partial_{y}F_{1}\Bigr)\\[4pt]
&=
\Bigl((x+3)-x,\;
\bigl[y-\frac{2z\sin x}{z^{2}+1}\bigr]-
\bigl[y-\frac{2z\sin x}{z^{2}+1}\bigr],\;
z-z\Bigr)\\[4pt]
&=\boxed{(3,0,0)} .
\end{aligned}
\]

Thus \(\operatorname{curl}F\) is the constant vector \((3,0,0)\).

---

### 2. Curl of \(G\)

\(G(x,y,z)=(0,\,z,\,0)\). Its curl is

\[
\operatorname{curl}G=
\Bigl(\partial_{y}0-\partial_{z}z,\;
\partial_{z}0-\partial_{x}0,\;
\partial_{x}z-\partial_{y}0\Bigr)
=\boxed{(-1,0,0)} .
\]

---

### 3. Curl of \(H=F+\lambda G\)

\[
\operatorname{curl}H
=\operatorname{curl}F+\lambda\,\operatorname{curl}G
=(3,0,0)+\lambda(-1,0,0)
=\bigl(3-\lambda,\;0,\;0\bigr).
\]

\(H\) is conservative iff this curl vanishes, i.e.

\[
3-\lambda =0\quad\Longrightarrow\quad \lambda=3 .
\]

---

### 4. Conclusion

Taking  

\[
\boxed{\lambda=3}
\]

the vector field  

\[
H=F+3G
\]

has zero curl on the whole \(\mathbb{R}^{3}\); because the domain is simply connected, \(H\) is therefore conservative. ∎
