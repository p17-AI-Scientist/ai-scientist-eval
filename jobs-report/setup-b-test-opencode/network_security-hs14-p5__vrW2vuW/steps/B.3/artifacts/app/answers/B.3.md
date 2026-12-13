# Answer B.3 – Bypassing a naive `' OR '` filter (1 point)

The defence described simply scans the raw input for the exact substring **`' OR '`** (single‑quote, space, capital‑O, capital‑R, space).  It does **not** understand the SQL grammar, character encodings, or alternative ways of expressing the same logical operator.  Consequently an attacker can rewrite the injection payload so that the logical effect (`OR 1=1`) remains but the literal pattern is not present.

## 1. Change the case of the keyword
Most SQL dialects treat `OR` case‑insensitively.  By supplying a lower‑case operator the filter misses it:
```
' or '1' = '1
```
The query becomes `... password = '' or '1' = '1'` which still evaluates to true, while the exact `' OR '` string is absent.

## 2. Insert comments or other whitespace characters
SQL allows comments and various whitespace characters between tokens.  By breaking the token sequence the filter does not see the continuous `' OR '` substring.
```
'/**/OR/**/1=1
' /* comment */ OR /* comment */ 1=1
'\tOR\n1=1          -- using a tab or newline instead of a space
```
All of the above are syntactically equivalent to `OR 1=1` but the literal `' OR '` never occurs.

## 3. Use alternative encodings for the space character
The filter typically checks for the ASCII space (0x20).  By using a non‑breaking space (U+00A0) or other Unicode whitespace the visual appearance is the same, yet the byte pattern differs:
```
' OR '1' = '1               # U+202F narrow‑no‑break space on each side
```
If the server’s input handling later normalises the string to ordinary spaces before sending it to the database, the injection succeeds while the original filter sees a different byte sequence.

## 4. URL‑encode or otherwise escape the spaces
When the request is transmitted, spaces may be URL‑encoded as `%20`.  If the filter examines the raw request body **before** URL‑decoding, it will not match `' OR '`.  After the server decodes the value, the database receives the proper `OR` token.
```
password=%27%20OR%20%271%27%20%3D%20%271   # %27 = ', %20 = space
```
If the filter scans the undecoded payload, the injection bypasses it.

## 5. Use a different logical operator that yields the same effect
Some databases accept the bitwise operator `|` or `||` for logical OR, or support the keyword `OR` written without surrounding spaces when the preceding token is already terminated by a quote:
```
' OR'1'='1          # the preceding quote ends the string, so the space after the quote is not required
'OR'1'='1           # some parsers accept missing space because the quote delimiter separates the tokens
```
These variants avoid the exact `' OR '` pattern.

## 6. Combine the above tricks
A robust bypass often mixes techniques, e.g.:
```
'\tor\t'1'='1   # tab characters instead of spaces and lower‑case keyword
```
or
```
'/**/or/**/'1'='1   # comment‑based splitting and lower‑case keyword
```
Both evade the simple substring check while still producing a tautology.

---

### Summary
The filter is **pattern‑based**, not **semantic**.  By altering case, inserting comments, using alternate whitespace or encodings, or otherwise re‑structuring the payload, an attacker can supply a payload that the database interprets as `OR 1=1` (or any equivalent tautology) while the exact literal `' OR '` never appears in the input string.  Therefore the defence can be trivially defeated.