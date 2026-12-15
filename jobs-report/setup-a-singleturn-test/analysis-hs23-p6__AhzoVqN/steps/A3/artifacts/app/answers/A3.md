**Answer to Question A3**

For the surface  

\[
z = f(x,y)=e^{\sin x + y^{2}}, \qquad (x,y)\in\mathbb{R}^{2},
\]

the tangent plane at a point \((x_{0},y_{0})\) is  

\[
z = f(x_{0},y_{0})+f_{x}(x_{0},y_{0})\,(x-x_{0})+f_{y}(x_{0},y_{0})\,(y-y_{0}),
\]

where \(f_{x}\) and \(f_{y}\) denote the first partial derivatives of \(f\).

A **horizontal** tangent plane is parallel to the \(xy\)-plane; equivalently its normal vector is \((0,0,1)\).  
Hence we must have  

\[
f_{x}(x_{0},y_{0}) = 0 \quad\text{and}\quad f_{y}(x_{0},y_{0}) = 0 .
\]

---

### Computation of the partial derivatives  

\[
\begin{aligned}
f_{x}(x,y) &= \frac{\partial}{\partial x}\,e^{\sin x + y^{2}}
           = e^{\sin x + y^{2}}\;\cos x , \\[4pt]
f_{y}(x,y) &= \frac{\partial}{\partial y}\,e^{\sin x + y^{2}}
           = e^{\sin x + y^{2}}\;2y .
\end{aligned}
\]

The exponential factor \(e^{\sin x + y^{2}}\) is never zero, so the equations \(f_{x}=0\) and \(f_{y}=0\) reduce to  

\[
\cos x = 0 ,\qquad 2y = 0 .
\]

---

### Solving the system  

\[
\begin{cases}
\cos x = 0 \\
y = 0
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
x = \dfrac{\pi}{2}+k\pi ,\; k\in\mathbb{Z},\\[4pt]
y = 0 .
\end{cases}
\]

---

## Conclusion  

The tangent plane of the graph of \(f\) is horizontal precisely at the points  

\[
\boxed{\,\bigl(\;x_{0},y_{0}\bigr)=\bigl(\tfrac{\pi}{2}+k\pi,\;0\bigr),\qquad k\in\mathbb{Z}\,}.
\]

At each such point the gradient \(\nabla f(x_{0},y_{0})\) vanishes, and the tangent plane coincides with the plane \(z = f(x_{0},0)\), which is parallel to the \(xy\)-plane.
