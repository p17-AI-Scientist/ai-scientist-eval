# Solution to Question 2

Let  
\[
\mathcal S_{3,\mathcal M}:=\{s\in C^2[a,b]: s|_{[t_{i-1},t_i]}\in \Pi_3 \text{ for all } i=1,\dots,n\},
\]
where \(\Pi_3\) denotes the cubic polynomials.

The complete cubic spline interpolant \(s_C\in \mathcal S_{3,\mathcal M}\) of \(p\) is characterized by
\[
s_C(t_i)=p(t_i)\quad(0\le i\le n),
\qquad
s_C'(a)=p'(a),\quad s_C'(b)=p'(b).
\]

Since \(p\) is the restriction of a cubic polynomial to \([a,b]\), it is \(C^2\) on \([a,b]\), and its restriction to every subinterval \([t_{i-1},t_i]\) is a cubic polynomial. Hence \(p\in\mathcal S_{3,\mathcal M}\). Moreover, \(p\) satisfies
\[
p(t_i)=p(t_i)\quad(0\le i\le n),
\qquad
p'(a)=p'(a),\quad p'(b)=p'(b).
\]
Thus \(p\) itself is a complete cubic spline interpolant of \(p\).

It remains only to note uniqueness. Suppose \(u,v\in\mathcal S_{3,\mathcal M}\) are two complete spline interpolants of the same data, and set \(q=u-v\). Then
\[
q(t_i)=0\quad(0\le i\le n),
\qquad
q'(a)=q'(b)=0.
\]
On each interval \([t_{i-1},t_i]\), \(q\) is cubic, so \(q'''=c_i\) is constant there. Integrating by parts piecewise gives
\[
\int_a^b (q'')^2\,dx
=
\sum_{i=1}^n \int_{t_{i-1}}^{t_i} q''q''\,dx
=
\sum_{i=1}^n\left(\left[q'q''\right]_{t_{i-1}}^{t_i}
-\int_{t_{i-1}}^{t_i} q'q'''\,dx\right).
\]
Because \(q\in C^2\), \(q''\) is continuous at the interior knots, and since \(q'(a)=q'(b)=0\), the boundary contributions vanish. Also,
\[
\int_{t_{i-1}}^{t_i} q'q'''\,dx
=
c_i\bigl(q(t_i)-q(t_{i-1})\bigr)=0,
\]
because \(q(t_i)=0\) for all \(i\). Therefore
\[
\int_a^b (q'')^2\,dx=0,
\]
so \(q''\equiv 0\). Hence \(q\) is linear. Since \(q(t_0)=q(t_n)=0\), we get \(q\equiv 0\). Thus the complete spline interpolant is unique, and consequently
\[
s_C=p.
\]
So the complete cubic spline interpolant always agrees with the cubic polynomial \(p\).

For the natural cubic spline, the boundary conditions are instead
\[
s_N''(a)=s_N''(b)=0.
\]
These need not be satisfied by \(p\).

Take
\[
[a,b]=[0,1],\qquad \mathcal M=\left\{0,\frac12,1\right\},\qquad p(x)=x^3.
\]
The natural cubic spline \(s_N\) for the values of \(p\) at the knots is
\[
s_N(x)=
\begin{cases}
\dfrac32 x^3-\dfrac18 x, & 0\le x\le \dfrac12,\\[1ex]
\dfrac32(1-x)^3-\dfrac18(1-x)+2x-1, & \dfrac12\le x\le 1.
\end{cases}
\]
One checks that
\[
s_N(0)=0=p(0),\qquad
s_N\!\left(\frac12\right)=\frac18=p\!\left(\frac12\right),
\qquad
s_N(1)=1=p(1),
\]
and that
\[
s_N''(0)=0,\qquad s_N''(1)=0.
\]
The two cubic pieces join with matching value, first derivative, and second derivative at \(x=\frac12\), so \(s_N\in\mathcal S_{3,\mathcal M}\). However,
\[
s_N\!\left(\frac14\right)
=
\frac32\cdot\frac1{64}-\frac18\cdot\frac14
=
-\frac1{128},
\]
whereas
\[
p\!\left(\frac14\right)=\left(\frac14\right)^3=\frac1{64}.
\]
Thus \(s_N\not\equiv p\). Therefore the natural cubic spline interpolant need not agree with the cubic polynomial \(p\).
