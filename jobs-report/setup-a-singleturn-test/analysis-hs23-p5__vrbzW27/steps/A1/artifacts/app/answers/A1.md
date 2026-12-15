**Solution**  

We consider the first‑order linear homogeneous differential equation  

\[
y'(x)+x^{\alpha}y(x)=0 ,\qquad x\in (0,\infty),\;\alpha\in\mathbb{R}.
\]

Because the equation is separable we may write  

\[
\frac{y'}{y}=-x^{\alpha}\qquad\Longrightarrow\qquad 
\frac{d}{dx}\bigl(\ln|y|\bigr)=-x^{\alpha}.
\]

Integrating from a fixed point \(x_{0}>0\) to an arbitrary \(x>0\) gives  

\[
\ln|y(x)|-\ln|y(x_{0})|=-\int_{x_{0}}^{x} t^{\alpha}\,dt .
\]

The antiderivative of \(t^{\alpha}\) depends on whether \(\alpha\neq -1\) or \(\alpha=-1\).

---

### 1. Case \(\displaystyle \alpha\neq -1\)

\[
\int t^{\alpha}\,dt =\frac{t^{\alpha+1}}{\alpha+1}+C .
\]

Hence  

\[
\ln|y(x)| = \ln|y(x_{0})| -
\Bigl[\frac{x^{\alpha+1}}{\alpha+1}-\frac{x_{0}^{\alpha+1}}{\alpha+1}\Bigr].
\]

Exponentiating and absorbing the factor 
\(\exp\!\bigl(\frac{x_{0}^{\alpha+1}}{\alpha+1}\bigr)\) into a new constant
\(C\in\mathbb{R}\) yields the general solution  

\[
\boxed{\,y(x)=C\;\exp\!\Bigl(-\frac{x^{\alpha+1}}{\alpha+1}\Bigr),\qquad
C\in\mathbb{R},\;x>0\,}.
\]

For \(C=0\) we obtain the trivial solution \(y\equiv 0\); for \(C\neq 0\) the
solution is everywhere positive (if \(C>0\)) or negative (if \(C<0\)), and
smooth on \((0,\infty)\).

---

### 2. Case \(\displaystyle \alpha=-1\)

Now the integral of \(t^{-1}\) is \(\ln t\):

\[
\int_{x_{0}}^{x} t^{-1}\,dt = \ln x - \ln x_{0}.
\]

Thus  

\[
\ln|y(x)| = \ln|y(x_{0})| - (\ln x - \ln x_{0})
          = \ln|y(x_{0})| + \ln x_{0} - \ln x .
\]

Exponentiating gives  

\[
|y(x)| = |y(x_{0})|\; \frac{x_{0}}{x},
\]

so, after allowing an arbitrary sign,  

\[
\boxed{\,y(x)=C\,x^{-1},\qquad C\in\mathbb{R},\;x>0\,}.
\]

Again \(C=0\) yields the trivial solution.

---

### 3. Summary

All real‑valued solutions \(y:(0,\infty)\to\mathbb{R}\) of the differential
equation \(y'+x^{\alpha}y=0\) are

\[
\boxed{
y(x)=
\begin{cases}
C\,\displaystyle\exp\!\Bigl(-\dfrac{x^{\alpha+1}}{\alpha+1}\Bigr), 
& \alpha\neq -1,\\[1.2ex]
C\,x^{-1}, & \alpha=-1,
\end{cases}\qquad C\in\mathbb{R}.
}
\]

These formulas include the zero solution (the choice \(C=0\)). The
expressions are well defined for every real \(\alpha\) and every
\(x>0\). ∎
