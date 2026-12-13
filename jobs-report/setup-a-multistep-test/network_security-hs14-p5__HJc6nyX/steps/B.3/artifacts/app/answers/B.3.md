**Answer – B.3 (1 pt)**  

---  

### 1. What the naïve defence does  

The server scans the raw user input for the **exact substring**  

```
␣OR␣
```

(i.e. a space, the three letters `OR`, then another space).  
If it finds that sequence it rejects the request; otherwise the input is passed unchanged to the query builder.

### 2. Why the check is insufficient  

SQL is a *language* that allows many syntactically equivalent ways to express the same logical operator.  The parser does **not** require the characters `OR` to be surrounded by literal spaces, nor even to appear in upper‑case.  Consequently, an attacker can craft an input that **does not contain the literal `␣OR␣`** but is still interpreted by the DBMS as a logical *OR*.

Below are concrete techniques that defeat the check while preserving the malicious effect.

---

## 2.1. Use a different representation of the logical operator  

| Payload (sent to server) | How the DBMS reads it | Why the check fails |
|--------------------------|-----------------------|----------------------|
| `' oR '1'='1`            | `OR` is case‑insensitive; DBMS treats `oR` as the logical OR. | No exact `␣OR␣` substring (different case). |
| `' oR/**/ '1'='1`        | `/**/` is a SQL comment; the parser ignores it, leaving `oR` as the operator. | Spaces are broken by the comment, so the literal pattern `␣OR␣` never appears. |
| `' oR/*comment*/'1'='1` | Same as above; comment can contain any characters, even newlines. | No plain `␣OR␣`. |
| `' oR%0a'1'='1`          | `%0a` (URL‑encoded newline) becomes a line‑break; the DBMS treats newline as whitespace, so `oR` is still recognized. | The server usually checks the *decoded* string after URL decoding; however many naïve scanners look at the undecoded string and miss the inserted newline. |
| `' oR%09'1'='1`          | `%09` is a tab character; again interpreted as whitespace by the DBMS. | The literal space‑OR‑space pattern is not present. |

Because the **SQL grammar treats any whitespace (space, tab, newline, comment) interchangeably**, any of the above payloads is parsed as

```
... WHERE username = '' OR '1'='1' ...
```

yet the defensive regular expression never matches.

---

## 2.2. Use alternative logical operators  

Many DBMSs support `||` (string‑concatenation) or the boolean operator `OR` expressed via `||` on boolean values, but a more reliable bypass is to use the **numeric shortcut** `1=1` combined with **short‑circuiting** through `LIKE` or `!=`:

* Payload: `' UNION SELECT ...` – not needed for simple bypass; but shows that the filter targeting only `OR` does not prevent other injection patterns.

---

## 2.3. Remove the spaces altogether  

SQL allows operators without surrounding spaces if the surrounding tokens make the parse unambiguous.

* Payload: `'OR'1'='1` → after concatenation the query becomes  

  ```sql
  ... username = ''OR'1'='1';
  ```

  The parser reads `'' OR '1'='1'` because the empty string terminates the first literal; the `OR` token is recognized even though there is no preceding space.

* The defender’s pattern `␣OR␣` is absent because there are **zero** spaces around the keyword.

---

## 2.4. Use SQL comments to hide the spaces  

SQL comment syntaxes (`--`, `#`, `/* … */`) can be placed **inside** the literal `' OR '` that the filter expects, thereby breaking the exact string while leaving the logical meaning intact.

* Payload: `' O/*comment*/R '1'='1`  

  After the DBMS removes the comment, the statement is parsed as  

  ```sql
  ... username = '' OR '1'='1';
  ```

  The defender’s naïve string match sees `␣O/*comment*/R␣`, not `␣OR␣`, and therefore does not reject the input.

---

## 2.5. URL‑encode or Unicode‑encode the characters  

If the filter operates on the raw request body before URL‑decoding, an attacker can send the keyword encoded:

* Payload (percent‑encoded): `%27%20o%52%20%271%27%20%3D%20%271%27`  

  This decodes to `' oR '1'='1` (case‑mixed) after the server decodes the request, but the filter that scans the **pre‑decoded** string never sees a literal space‑OR‑space sequence.

* Unicode homoglyphs (e.g., using Cyrillic `ОR` where Cyrillic `О` looks like Latin `O`) may also bypass a simple byte‑wise scan while still being accepted by the DBMS if the connection collation treats them as the same character.  

---

### 3. Formal reasoning about the bypass  

1. **The defence checks a *syntactic* pattern** (`␣OR␣`) on the *raw* input string.  
2. **SQL parsing is defined on the *decoded* token stream**, where:  
   * Whitespace can be any of `{space, tab, newline, comment}`;  
   * Keywords are case‑insensitive;  
   * Comments are removed before tokenisation.  
3. Therefore, there exists a **mapping** `f` from attacker‑controlled raw strings `x` to SQL token streams `τ = parse(decode(x))`.  
4. The defence accepts `x` iff `x` does **not** contain the literal pattern `␣OR␣`.  
5. The attacker chooses `x` such that `τ` contains the logical operator `OR` (or an equivalent construct) while `x` does **not** contain the literal pattern.  
6. Since `f` is not injective with respect to the pattern (different `x` can produce the same `τ`), the condition “no `␣OR␣` in `x`” is **not sufficient** to guarantee “no logical OR in `τ`”.  

Thus the defence is **logically incomplete** and can be defeated.

---

### 4. Summary  

The server’s check for the exact substring `' OR '` can be bypassed by:

* altering the case (`oR`),  
* inserting comments or alternative whitespace (`/*…*/`, `\t`, `\n`),  
* removing spaces altogether (`'OR'`),  
* URL‑ or Unicode‑encoding the characters,  

all of which produce a valid `OR` operator after SQL parsing while evading the naïve substring test.  

Hence, a robust defence must **avoid blacklist‑style filtering** and instead use **parameterised queries / prepared statements**, which separate data from code and eliminate the injection vector entirely.
