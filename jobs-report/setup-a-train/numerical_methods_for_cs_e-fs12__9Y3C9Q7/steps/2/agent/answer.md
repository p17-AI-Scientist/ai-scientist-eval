## Complete cubic spline case

Let \(\mathcal S_{3,\mathcal M}\) denote the usual space of cubic splines: functions in \(C^2[a,b]\) whose restriction to each interval \([t_{i-1},t_i]\) is a cubic polynomial.

The complete cubic spline interpolant \(S\) of \(p\) satisfies
\[
S(t_i)=p(t_i)\quad (i=0,\dots,n),
\]
and the clamped endpoint conditions
\[
S'(t_0)=p'(t_0),\qquad S'(t_n)=p'(t_n).
\]
Since \(p\) is the restriction of one cubic polynomial to \([a,b]\), it is certainly a cubic spline on \(\mathcal M\), i.e. \(p\in\mathcal S_{3,\mathcal M}\), and it satisfies all these interpolation and endpoint derivative conditions.

It remains to note that the complete cubic spline interpolant is unique. Indeed, if \(S,T\) are two complete cubic spline interpolants of the same data, set \(e=S-T\). Then
\[
e(t_i)=0\quad (i=0,\dots,n),\qquad e'(t_0)=e'(t_n)=0.
\]
On each interval \((t_{i-1},t_i)\), let \(e'''=c_i\), which is constant because \(e\) is cubic there. Since \(e\in C^2\), integrating by parts on each subinterval gives
\[
\int_a^b (e'')^2\,dx
= \sum_i\left([e'e'']_{t_{i-1}}^{t_i}
-\int_{t_{i-1}}^{t_i} e'e'''\,dx\right).
\]
The interior boundary terms cancel because \(e''\) is continuous, and the endpoint terms vanish because \(e'(t_0)=e'(t_n)=0\). Also,
\[
\int_{t_{i-1}}^{t_i} e'e'''\,dx
= c_i\bigl(e(t_i)-e(t_{i-1})\bigr)=0.
\]
Hence
\[
\int_a^b (e'')^2\,dx=0,
\]
so \(e''\equiv 0\). Thus \(e\) is linear. Since \(e(t_0)=e(t_1)=0\), it follows that \(e\equiv 0\). Therefore \(S=T\), proving uniqueness.

Consequently, because \(p\) itself is a feasible complete cubic spline interpolant, the unique complete cubic spline interpolant must satisfy
\[
S=p.
\]

## Natural cubic spline case

The natural spline imposes instead the endpoint conditions
\[
S''(a)=0,\qquad S''(b)=0.
\]
These need not hold for \(p\).

For example, take \([0,1]\), knots
\[
0<\frac12<1,
\]
and
\[
p(x)=x^3.
\]
Then
\[
p''(x)=6x,
\]
so
\[
p''(0)=0,\qquad p''(1)=6\ne 0.
\]
Thus \(p\) itself is not a natural cubic spline. Equivalently, the natural cubic spline \(N\) must satisfy \(N''(1)=0\), whereas \(p''(1)=6\), so \(N\neq p\).

For a concrete check, solving the natural spline equations for this example gives second derivative \(M_1=\frac92\) at \(x=\frac12\), with \(M_0=M_2=0\), and on \([0,\frac12]\)
\[
N(x)=\frac32x^3-\frac18x.
\]
Hence
\[
N\!\left(\frac14\right)
= \frac32\cdot\frac1{64}-\frac1{32}
= -\frac1{128}
\ne \frac1{64}
= p\!\left(\frac14\right).
\]
Therefore the natural cubic spline interpolant does not always agree with the original cubic polynomial \(p\).
