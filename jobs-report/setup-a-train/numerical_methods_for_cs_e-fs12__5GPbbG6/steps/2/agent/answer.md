Let \(S\) denote the complete cubic spline interpolant of \(p\) with knots
\[
a=t_0<t_1<\cdots<t_n=b.
\]
Since \(p\) is the restriction of a cubic polynomial, it satisfies \(p\in \mathcal S_{3,\mathcal M}\): on every subinterval \([t_i,t_{i+1}]\) it is a cubic polynomial, and globally it is \(C^\infty\), hence \(C^2\).

A complete cubic spline interpolant must satisfy
\[
S(t_i)=p(t_i)\quad (i=0,\dots,n),\qquad S'(a)=p'(a),\qquad S'(b)=p'(b).
\]
The function \(p\) itself satisfies all these conditions. Moreover, the complete cubic spline interpolant is unique. Indeed, if \(M_i=S''(t_i)\), then the \(M_i\) satisfy the usual tridiagonal moment equations. With \(h_i=t_{i+1}-t_i\) and \(y_i=p(t_i)\), the interior equations are
\[
\frac{h_{i-1}}6 M_{i-1}+\frac{h_{i-1}+h_i}{3}M_i+\frac{h_i}{6}M_{i+1}
=
\frac{y_{i+1}-y_i}{h_i}-\frac{y_i-y_{i-1}}{h_{i-1}},
\]
and the complete boundary conditions give
\[
2M_0+M_1=\frac{6}{h_0}\left(\frac{y_1-y_0}{h_0}-p'(a)\right),
\]
\[
M_{n-1}+2M_n=\frac{6}{h_{n-1}}\left(p'(b)-\frac{y_n-y_{n-1}}{h_{n-1}}\right).
\]
The coefficient matrix is strictly diagonally dominant, hence nonsingular, so the \(M_i\) are uniquely determined. Since on each interval the cubic is uniquely determined by the two endpoint values and the two endpoint second derivatives, the complete cubic spline is unique. Therefore the complete cubic spline interpolant of \(p\) must be \(p\) itself.

The natural cubic spline need not agree with \(p\), because it is required to satisfy
\[
S''(a)=S''(b)=0,
\]
whereas a cubic polynomial \(p\) need not have vanishing second derivative at the endpoints.

As an explicit counterexample, take \([0,2]\), knots
\[
\mathcal M=\{0,1,2\},
\]
and
\[
p(x)=x^3.
\]
Then \(p(0)=0\), \(p(1)=1\), \(p(2)=8\), but
\[
p''(0)=0,\qquad p''(2)=12\neq 0,
\]
so \(p\) itself is not a natural cubic spline.

The natural cubic spline interpolant for these data is
\[
S(x)=
\begin{cases}
\dfrac32 x^3-\dfrac12 x, & 0\le x\le 1,\\[2mm]
\dfrac32(2-x)^3-\dfrac12(2-x)+8x-8, & 1\le x\le 2.
\end{cases}
\]
One checks that \(S(0)=0\), \(S(1)=1\), \(S(2)=8\), that \(S\) is \(C^2\) at the interior knot \(x=1\), and that
\[
S''(0)=0,\qquad S''(2)=0.
\]
Thus \(S\) is the natural cubic spline interpolant. However,
\[
S\!\left(\frac12\right)
=
\frac32\cdot\frac18-\frac12\cdot\frac12
=
-\frac1{16},
\]
while
\[
p\!\left(\frac12\right)
=
\left(\frac12\right)^3
=
\frac18.
\]
Hence \(S\not\equiv p\). Therefore the complete cubic spline interpolant of \(p\) always agrees with \(p\), but the natural cubic spline interpolant need not.
