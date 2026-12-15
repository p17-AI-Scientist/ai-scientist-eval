**Answer to Question A4**

---

### 1.  Jacobian of \(f\)

For  

\[
f(x,y)=e^{\sin x+y^{2}}\qquad (x,y)\in\mathbb R^{2},
\]

the partial derivatives are  

\[
\frac{\partial f}{\partial x}(x,y)=e^{\sin x+y^{2}}\cos x ,\qquad
\frac{\partial f}{\partial y}(x,y)=e^{\sin x+y^{2}}\;2y .
\]

Hence the Jacobian matrix (gradient row) is  

\[
J_{f}(x,y)=\bigl[\,e^{\sin x+y^{2}}\cos x\;\;,\;\;e^{\sin x+y^{2}}\,2y\,\bigr].
\tag{1}
\]

---

### 2.  Jacobian of \(g\)

\[
g(t)=\bigl(-t,\;\sqrt{\ln(t^{2}+4)+\sin t}\bigr),\qquad t\in\mathbb R .
\]

Write the second component as  

\[
h(t)=\bigl(\ln(t^{2}+4)+\sin t\bigr)^{1/2}.
\]

Then  

\[
\begin{aligned}
\frac{d}{dt}(-t)&=-1,\\[4pt]
h'(t)&=\frac{1}{2}\bigl(\ln(t^{2}+4)+\sin t\bigr)^{-1/2}
      \Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr)\\[4pt]
     &=\frac{1}{2\sqrt{\ln(t^{2}+4)+\sin t}}
        \Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr).
\end{aligned}
\]

Thus  

\[
J_{g}(t)=\begin{bmatrix}
-1\\[4pt]
\displaystyle \frac{1}{2\sqrt{\ln(t^{2}+4)+\sin t}}
        \Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr)
\end{bmatrix}.
\tag{2}
\]

---

### 3.  Evaluate \(J_f\) at the point \(g(t)\)

Insert \(x=-t\) and \(y=\sqrt{\ln(t^{2}+4)+\sin t}\) into (1).  
Because  

\[
\begin{aligned}
\sin(-t) &=-\sin t,\\
y^{2}&=\ln(t^{2}+4)+\sin t,
\end{aligned}
\]

the exponent becomes  

\[
\sin(-t)+y^{2}= -\sin t+\ln(t^{2}+4)+\sin t=\ln(t^{2}+4),
\]

so \(e^{\sin(-t)+y^{2}}=e^{\ln(t^{2}+4)}=t^{2}+4\).

Consequently  

\[
J_{f}\bigl(g(t)\bigr)=
\Bigl[\;(t^{2}+4)\cos t\;\;,\;\;(t^{2}+4)\,2\sqrt{\ln(t^{2}+4)+\sin t}\;\Bigr].
\tag{3}
\]

---

### 4.  Product \(J_f(g(t))\;J_g(t)\)

Multiplying the \(1\times2\) matrix (3) with the \(2\times1\) matrix (2) gives a single scalar:

\[
\begin{aligned}
J_f(g(t))\,J_g(t)
&= (t^{2}+4)\cos t\;(-1)
   +(t^{2}+4)\,2\sqrt{A}\;
   \frac{1}{2\sqrt{A}}\Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr)\\[4pt]
&= -(t^{2}+4)\cos t
   +(t^{2}+4)\Bigl(\frac{2t}{t^{2}+4}+\cos t\Bigr)\\[4pt]
&= -(t^{2}+4)\cos t + 2t + (t^{2}+4)\cos t\\[4pt]
&= 2t,
\end{aligned}
\]

where we have set \(A:=\ln(t^{2}+4)+\sin t\) for brevity.  

Thus, for **every** \(t\in\mathbb R\),

\[
\boxed{\,J_f(g(t))\;J_g(t)=2t\,}.
\]

---

### 5.  Consistency check (chain rule)

The composition \(f\circ g\) can be computed directly:

\[
\begin{aligned}
(f\circ g)(t)
&=e^{\sin(-t)+\bigl(\sqrt{\ln(t^{2}+4)+\sin t}\bigr)^{2}}\\
&=e^{-\sin t+\ln(t^{2}+4)+\sin t}=e^{\ln(t^{2}+4)}=t^{2}+4 .
\end{aligned}
\]

Differentiating, \((f\circ g)'(t)=2t\), which coincides with the result obtained above, confirming the correctness of the Jacobian product.

---

**Hence the required product of Jacobian matrices is the scalar function \(2t\).**
