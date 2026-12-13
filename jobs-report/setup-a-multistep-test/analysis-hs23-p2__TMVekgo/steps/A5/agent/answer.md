**A5 – Integral über die sphärische Schale \(U\)**  

\[
U=\{(x,y,z)\in\mathbb R^{3}\mid 1\le x^{2}+y^{2}+z^{2}\le 2\}
     =\{(r,\theta ,\varphi )\mid 1\le r^{2}\le 2\}
\]

mit den üblichen sphärischen Koordinaten  

\[
x=r\sin\theta\cos\varphi,\qquad 
y=r\sin\theta\sin\varphi,\qquad 
z=r\cos\theta,
\]
\[
r\ge 0,\;\theta\in[0,\pi],\;\varphi\in[0,2\pi],
\]
und dem Jacobian \(\displaystyle \frac{\partial(x,y,z)}{\partial(r,\theta ,\varphi)}=r^{2}\sin\theta\).

---

### 1.  Umformung des Integranden  

\[
x^{2}+y^{2}+z^{2}=r^{2}
\qquad\Longrightarrow\qquad
\frac{1}{x^{2}+y^{2}+z^{2}}=\frac{1}{r^{2}}.
\]

Das Volumenelement wird zu  

\[
dx\,dy\,dz = r^{2}\sin\theta \,dr\,d\theta \,d\varphi .
\]

Damit lautet das zu integrierende Produkt  

\[
\frac{1}{r^{2}}\; r^{2}\sin\theta \,dr\,d\theta\,d\varphi
= \sin\theta \,dr\,d\theta\,d\varphi .
\]

---

### 2.  Integrationsbereich  

Aus \(1\le r^{2}\le 2\) folgt  

\[
1\le r^{2}\le 2\;\Longrightarrow\; 1\le r\le\sqrt{2}.
\]

\(\theta\) und \(\varphi\) übernehmen die vollen Winkelintervalle eines vollständigen
Körpers:

\[
0\le\theta\le\pi,\qquad 0\le\varphi\le 2\pi .
\]

---

### 3.  Ausführen des Integrals  

\[
\begin{aligned}
\int_{U}\frac{1}{x^{2}+y^{2}+z^{2}}\,dx\,dy\,dz
&= \int_{r=1}^{\sqrt{2}} \int_{\theta=0}^{\pi}
   \int_{\varphi=0}^{2\pi}
   \sin\theta \; d\varphi\, d\theta\, dr \\[4pt]
&= \Bigl(\int_{1}^{\sqrt{2}} dr\Bigr)
   \Bigl(\int_{0}^{\pi}\sin\theta\,d\theta\Bigr)
   \Bigl(\int_{0}^{2\pi} d\varphi\Bigr) \\[4pt]
&= (\sqrt{2}-1)\;\bigl[-\cos\theta\bigr]_{0}^{\pi}\;(2\pi) \\[4pt]
&= (\sqrt{2}-1)\;( -\cos\pi +\cos0 )\;(2\pi) \\[4pt]
&= (\sqrt{2}-1)\;( -(-1)+1 )\;(2\pi) \\[4pt]
&= (\sqrt{2}-1)\;(2)\;(2\pi) \\[4pt]
&= 4\pi\,(\sqrt{2}-1).
\end{aligned}
\]

---

## Ergebnis  

\[
\boxed{\displaystyle 
\int_{U}\frac{1}{x^{2}+y^{2}+z^{2}}\,dx\,dy\,dz
=4\pi\,\bigl(\sqrt{2}-1\bigr)}.
\]

Der Wert erscheint logisch: das ursprüngliche Integral reduziert sich nach
Umstellung auf die reine Radiallänge, weil der Faktor \(1/r^{2}\) exakt das
\(r^{2}\) des Volumenelements kompensiert. Die übrigen Winkelintegrale liefern
die Oberfläche eines Einheitskugel­scheibchen (\(2\pi\)) und den Faktor
\(\int_{0}^{\pi}\sin\theta\,d\theta =2\).
