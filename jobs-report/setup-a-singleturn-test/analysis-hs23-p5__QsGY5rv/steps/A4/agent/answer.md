Um die Lösung des Anfangswertproblems \( y' + y = x^3 \) mit der Anfangsbedingung \( y(1) = 1 \) zu finden, gehen wir wie folgt vor:

1. **Lösen der homogenen Differentialgleichung:**

   Die zugehörige homogene Differentialgleichung lautet:
   \[
   y' + y = 0
   \]
   Die Lösung dieser homogenen Gleichung ist:
   \[
   y_h(x) = C e^{-x}
   \]
   wobei \( C \) eine Konstante ist.

2. **Finden einer speziellen Lösung der inhomogenen Differentialgleichung:**

   Wir suchen eine spezielle Lösung \( y_p \) der inhomogenen Differentialgleichung \( y' + y = x^3 \). Da die rechte Seite ein Polynom dritten Grades ist, nehmen wir an, dass \( y_p \) ein Polynom der Form:
   \[
   y_p(x) = Ax^3 + Bx^2 + Cx + D
   \]
   ist. Durch Einsetzen in die Differentialgleichung erhalten wir:
   \[
   y_p'(x) + y_p(x) = 3Ax^2 + 2Bx + C + Ax^3 + Bx^2 + Cx + D = x^3
   \]
   Durch Koeffizientenvergleich erhalten wir:
   \[
   A = 1, \quad 3A + B = 0, \quad 2B + C = 0, \quad C + D = 0
   \]
   Lösen dieser Gleichungen ergibt:
   \[
   A = 1, \quad B = -3, \quad C = 6, \quad D = -6
   \]
   Somit ist die spezielle Lösung:
   \[
   y_p(x) = x^3 - 3x^2 + 6x - 6
   \]

3. **Allgemeine Lösung der inhomogenen Differentialgleichung:**

   Die allgemeine Lösung der inhomogenen Differentialgleichung ist die Summe der homogenen Lösung und der speziellen Lösung:
   \[
   y(x) = y_h(x) + y_p(x) = C e^{-x} + x^3 - 3x^2 + 6x - 6
   \]

4. **Anwenden der Anfangsbedingung:**

   Wir setzen \( y(1) = 1 \) ein, um die Konstante \( C \) zu bestimmen:
   \[
   1 = C e^{-1} + 1 - 3 + 6 - 6
   \]
   Vereinfachen ergibt:
   \[
   1 = C e^{-1} - 2
   \]
   \[
   C e^{-1} = 3
   \]
   \[
   C = 3 e
   \]

5. **Endgültige Lösung:**

   Die Lösung des Anfangswertproblems ist daher:
   \[
   y(x) = 3 e^{1 - x} + x^3 - 3x^2 + 6x - 6
   \]

\[
\boxed{y(x) = 3 e^{1 - x} + x^3 - 3x^2 + 6x - 6}
\]
