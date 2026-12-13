**Answer – B.4 (1 pt)**  

---  

### 1. What the defence does  

The web‑service scans the *raw* user input for the character **‘=’** (the equals sign).  
If the substring ‘=’ appears anywhere, the request is rejected; otherwise the input is handed to the SQL builder.

### 2. Why checking for ‘=’ is still insufficient  

SQL is a **language** whose semantics are defined on the *parsed token stream*, not on the literal characters that the client sends.  
Several facts make a simple “contains ‘=’” test **incomplete**:

| Fact | Consequence for the attacker |
|------|------------------------------|
| Equality can be expressed with other operators (`LIKE`, `IS`, `BETWEEN … AND …`, `IN (…)`) that are logically equivalent to a tautology. | The payload need not contain ‘=’. |
| The DBMS treats any whitespace (space, tab, newline, comment) as token separators. | The ‘=’ can be hidden inside a comment or encoded, so the literal ‘=’ never appears in the visible string. |
| SQL keywords are case‑insensitive and can be mixed with comments (`OR/**/`). | The pattern ‘=’ can be split by a comment (`/*=*/`). |
| The request is URL‑decoded *after* the filter runs in many naïve implementations. | The attacker can send a percent‑encoded ‘=’ (`%3D`) which the filter does not see, but which the DBMS receives after decoding. |
| Some DBMSs allow the binary representation of characters (`CHAR(61)` for ‘=’) to be used in expressions. | No literal ‘=’ appears in the request. |

Because of these properties, an attacker can construct a payload that **produces a tautological condition** while the raw string that the filter examines contains **no plain ‘=’** character.

### 3. Concrete bypass techniques  

Below are payloads that would be **accepted** by the naïve “no ‘=’” filter yet still cause the SQL statement to evaluate to **TRUE**.

| Technique | Example payload (sent to server) | How the DBMS parses it | Why the filter misses ‘=’ |
|-----------|----------------------------------|------------------------|---------------------------|
| **Use a different comparison operator** | `' OR '1' LIKE '1' -- ` | `... WHERE username='' OR '1' LIKE '1'` → `LIKE` is a true predicate. | No ‘=’ character is present. |
| **Use the `IN` operator** | `' OR 'a' IN ('a') -- ` | `... OR 'a' IN ('a')` → always true. | No ‘=’. |
| **Use `BETWEEN … AND …`** | `' OR 0 BETWEEN 0 AND 1 -- ` | `0 BETWEEN 0 AND 1` evaluates to true. | No ‘=’. |
| **Exploit boolean constants** | `' OR 1 -- ` | After `OR` the constant `1` is interpreted as the boolean **TRUE** (MySQL treats non‑zero numbers as true). | No ‘=’. |
| **Hide ‘=’ inside a comment** | `' OR '1' /*=*/ '1' -- ` | The comment `/*=*/` is stripped, leaving `OR '1'  '1'` which the parser interprets as `OR '1'='1'`. | The raw string contains the characters `/*=*/`, not a standalone ‘=’. |
| **Split ‘=’ with whitespace/comments** | `' OR '1' =/*comment*/ '1' -- ` | After comment removal the parser sees `'1'='1'`. | The filter looks for the literal sequence `'='`; the comment interrupts it. |
| **URL‑encode the equals sign** | `%27%20OR%20%271%27%20%253D%20%271%27` (decodes to `' OR '1' = '1'`) | The web framework decodes `%3D` → ‘=’ before the query is built. | The filter inspects the undecoded string, which contains `%3D` but not ‘=’. |
| **Use the `CHAR()` function** | `' OR CHAR(49,61,49) -- ` (49=`'1'`, 61=`'='`, 49=`'1'`) | `CHAR(49,61,49)` yields the string `'1=1'`; the DBMS treats a non‑empty string in a boolean context as true. | No literal ‘=’ appears; the equality is generated at runtime. |
| **Leverage `IS NULL` / `IS NOT NULL`** | `' OR 1 IS NOT NULL -- ` | `1 IS NOT NULL` is always true. | No ‘=’. |

All of the payloads above **bypass** the filter because the raw HTTP payload does not contain an unescaped, unencoded ‘=’ character, yet the SQL statement that finally reaches the database contains a condition that evaluates to true.

### 4. Formal justification  

1. Let `x` be the raw input string examined by the filter.  
2. The filter’s acceptance condition is  

   \[
   \neg(\text{‘=’} \in x).
   \]

3. The DBMS receives the *decoded* and *comment‑stripped* token stream  

   \[
   \tau = \text{parse}(\text{decode}(x)).
   \]

4. The attacker chooses `x` such that  

   * `x` satisfies the filter (no literal ‘=’), and  
   * `τ` contains a **tautology** `θ` (e.g., `1`, `'1' LIKE '1'`, `1 IS NOT NULL`).  

5. Since `decode` and comment removal are **non‑injective** with respect to the character ‘=’, condition (2) does **not** imply the absence of a tautology in `τ`.  

Therefore the filter is **unsound**: there exist inputs that pass it while still yielding a malicious, always‑true predicate.

### 5. Summary  

Even though the service rejects any input that directly contains the equals sign, an attacker can:

* replace the equality test with an equivalent operator (`LIKE`, `IN`, `BETWEEN`, `IS NOT NULL`);  
* hide the ‘=’ inside comments or split it with whitespace;  
* encode it (URL‑encoding, `CHAR(61)`, Unicode homoglyphs); or  
* avoid any comparison at all and rely on a constant true expression (`OR 1`).

All these techniques produce a **valid SQL injection** while evading a simple “contains ‘=’” check. A robust defence must therefore avoid black‑list filtering and instead use **parameterised queries / prepared statements**, which separate data from SQL code entirely.
