The user wants to find the conditional probability density function (PDF) of $L$ given $M$, denoted as $f_{L|M}(u|v)$.

1.  **Recall the definition of conditional PDF**:
    $f_{L|M}(u|v) = \frac{f_{L,M}(u,v)}{f_M(v)}$.

2.  **Retrieve previous results**:
    *   From Question A, the marginal PDF of $M$ is $f_M(v) = 3v^2$ for $v \in [0, 1]$.
    *   From Question B, the joint PDF of $L$ and $M$ is $f_{L,M}(u,v) = 6(v-u)$ for $0 \le u \le v \le 1$.

3.  **Construct the conditional PDF**:
    *   The support is defined by $0 \le u \le v \le 1$. Given $M=v$, the condition becomes $0 \le u \le v$.
    *   Substitute the expressions:
        $f_{L|M}(u|v) = \frac{6(v-u)}{3v^2}$.
    *   Simplify:
        $f_{L|M}(u|v) = \frac{2(v-u)}{v^2}$.

4.  **Format the answer**:
    *   State the formula.
    *   Plug in the values.
    *   Simplify.
    *   Define the domain clearly.

5.  **Language**: German.

    *   Step 1: Definition of conditional density.
    *   Step 2: Use results from A and B.
    *   Step 3: Calculation.
    *   Step 4: Result.

    Result:
    $f_{L|M}(u|v) = \frac{2(v-u)}{v^2}$ for $0 \le u \le v$.

    Let's double check integration to make sure it's a valid PDF.
    $\int_0^v \frac{2(v-u)}{v^2} du = \frac{2}{v^2} \int_0^v (v-u) du = \frac{2}{v^2} [vu - \frac{u^2}{2}]_0^v = \frac{2}{v^2} (v^2 - v^2/2) = \frac{2}{v^2} (v^2/2) = 1$.
    Yes, it integrates to 1.

    Now, write it down in the requested format.

    Answer file content:
    Die bedingte Wahrscheinlichkeitsdichtefunktion von $L$ gegeben $M=v$ ist definiert als:
    $$f_{L|M}(u|v) = \frac{f_{L,M}(u,v)}{f_M(v)}.$$

    Wir verwenden die Ergebnisse aus den Teilaufgaben A und B:
    1. Die gemeinsame Dichte ist $f_{L,M}(u,v) = 6(v-u)$ für $0 \le u \le v \le 1$.
    2. Die Randdichte von $M$ ist $f_M(v) = 3v^2$ für $0 \le v \le 1$.

    Für $v \in (0, 1]$ ergibt sich damit:
    $$f_{L|M}(u|v) = \frac{6(v-u)}{3v^2} = \frac{2(v-u)}{v^2}.$$

    Da $f_{L,M}(u,v)$ nur für $u \le v$ ungleich null ist, gilt auch für die bedingte Dichte die Einschränkung $0 \le u \le v$.

    Zusammenfassend lautet die bedingte Dichte:
    $$f_{L|M}(u|v) = \begin{cases} \frac{2(v-u)}{v^2} & \text{für } 0 \le u \le v, \\ 0 & \text{sonst}. \end{cases}$$
    (Für $v=0$ ist die Dichte nicht definiert, aber da $M$ eine stetige Verteilung hat, ist dies ein Ereignis der Wahrscheinlichkeit 0.)

    Final check of the question phrasing: "Berechne die bedingte Wahrscheinlichkeitsdichte von $L$ gegeben $M$."
    The output should be the function.

    Let's produce the output.
