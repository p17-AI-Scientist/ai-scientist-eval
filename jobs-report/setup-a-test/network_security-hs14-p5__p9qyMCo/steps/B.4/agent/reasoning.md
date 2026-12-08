The user wants an answer to Question B.4 about defeating a defense mechanism in SQL injection.
The defense checks for the equals sign `=` in the input.
The previous example payloads were `' OR '1' = '1` and `' OR 'a' = 'a`.
The goal is to bypass authentication or cause data leakage without using `=`.

One common way to achieve the same logical effect as `' OR '1' = '1` (which is a tautology, always true) is to use the `LIKE` operator or comparison operators like `<` or `>`, or mathematical operations.
However, the most direct equivalent that doesn't require `=` is using the `LIKE` operator or simply using a comparison that is always true without `=`.
Wait, `LIKE` is a keyword. The prompt says the service checks for `=`. It doesn't mention checking for other keywords.
Another approach: In SQL, `OR 1=1` is equivalent to `OR 1 LIKE 1`? No, `LIKE` is string matching.
What about `OR 'a' LIKE 'a%'`?
Or simply `OR 1 < 2`. This is always true and doesn't use `=`.
Or `OR 2 > 1`.
Or `OR 1 IS NOT NULL`.

Let's look at the previous context. The payload was `' OR '1' = '1`. This implies a string comparison context.
If the query is `SELECT * FROM Users WHERE username = 'INPUT' ...`, inserting `' OR 1 < 2` becomes:
`SELECT * FROM Users WHERE username = '' OR 1 < 2 ...`
This evaluates to true for every row.
Does this require `=`? No.
Does it require specific characters other than `1 < 2`?
The prompt says the service checks for `=`. It does not say it checks for `<` or `>`.

Another classic SQLi bypass for `=` checks is using the `LIKE` operator.
`' OR 1 LIKE 1`
This might be interpreted as a string comparison.

However, `OR 1<2` is simpler and robust.
Let's consider the structure. The payload needs to close the string and add a tautology.
Original: `' OR '1' = '1`
Payload with `<`: `' OR 1 < 2`
Resulting query: `... WHERE username = '' OR 1 < 2 ...`
This works perfectly.

Another option: `' OR 1 IS NOT NULL`
Another option: `' OR 1 IN (1)`

The prompt asks "How can this check be defeated?".
The answer should explain that the defense is specific to the `=` operator and can be bypassed by using other logical operators that always evaluate to true.
Examples: `<`, `>`, `LIKE`, `IS NULL`, `IS NOT NULL`.

Let's formulate the answer.
The defense checks for `=`.
The attacker can use operators that are logically equivalent in creating a tautology but do not use `=`.
For example, using `<` or `>`.
Payload: `' OR 1 < 2`
Explanation: The query becomes `WHERE username = '' OR 1 < 2`. Since `1 < 2` is always true, the OR condition is satisfied for all rows.

Alternatively, `LIKE`.
Payload: `' OR 1 LIKE 1`
This might work depending on types, but `<` is safer for numbers.
If the field is a string, `' OR 1 < 2` might require implicit casting, but SQL usually handles `1 < 2` fine if it's not strictly typed to the username column's type in a way that causes errors (though the username is in quotes).
Actually, `username = ''` is false. `1 < 2` is true. `False OR True` is True.
This seems the most robust answer.

Let's double check if there are other interpretations.
Maybe checking for `=` implies checking for string equality.
What if the attacker uses `LIKE`? `' OR 'a' LIKE 'a%'`. This avoids `=`.
But `1 < 2` is simpler.

I will provide the `<` or `>` operator argument.

Structure of the answer:
1. Identify the weakness: The defense is specific to the `=` operator.
2. Propose the bypass: Use a different logical operator that creates a tautology (a condition always true).
3. Example: Use `<` or `>`.
4. Payload: `' OR 1 < 2`
5. Explanation of execution: The resulting query evaluates the `OR` clause with a true condition, returning all records.

Refining the "Rigorous reasoning":
The SQL parser evaluates logical expressions. The `OR` operator returns true if either operand is true. The check for `=` prevents `1=1`. However, `1<2` is also a tautology.
The input `' OR 1 < 2` closes the initial string and introduces a numeric comparison that is always true.

Another possibility: `OR 1 IS NOT NULL`.
But `<` is more standard for "comparison bypass".

Let's stick to `<`.

Wait, is there a restriction on characters? The prompt only mentions checking for `=`.
So `<` is allowed.

Answer draft:
The check can be defeated by using a different comparison operator that results in a logical tautology (an expression that is always true) without using the equals sign. For instance, the less-than operator (`<`) or greater-than operator (`>`) can be used.

Example payload: `' OR 1 < 2`

Reasoning:
When this input is inserted into the query, assuming the query is `SELECT * FROM Users WHERE username = 'INPUT'`, the resulting SQL becomes:
`SELECT * FROM Users WHERE username = '' OR 1 < 2 ...`

The database evaluates the `WHERE` clause as follows:
1. `username = ''` is likely false for the specific user trying to log in (or simply irrelevant because of the OR).
2. `1 < 2` evaluates to TRUE.
3. Since the `OR` operator requires only one condition to be true, the entire `WHERE` clause evaluates to TRUE for every row in the database.

Thus, the server returns all records, effectively bypassing the authentication or data filtering logic, despite the absence of the `=` character.

This looks solid.

One small detail: The prompt asks about checking for `=`.
Does it imply checking for `1=1`? No, just `=`.
So `1<2` is a valid counter-example.

Another angle: `LIKE`.
`' OR 1 LIKE 1`
This works if types are compatible or coerced.
`' OR 'a' LIKE 'a%'`
This is safer for strings.
But `1<2` is generally accepted as the standard answer for "bypassing = check" in these exams unless there are constraints.
I will mention `<` or `>` as the primary method.

Final check of the question phrasing: "How can the server's defence be defeated?"
It asks for the method.
Method: Use alternative logical operators.
Example: `<`, `>`, `LIKE`, `IS NOT NULL`.
I will write the answer clearly.

One potential pitfall: Does the input string contain spaces?
The defense in B.3 was `' OR '`.
The defense in B.4 is `=`.
So spaces are likely allowed.
If spaces were blocked, it would be harder, but the prompt doesn't say spaces are blocked.

I will formulate the response now.

Content:
The defense can be defeated by substituting the equals sign (`=`) with a different logical operator that constructs a tautology (an expression that is always true).

A common and effective substitution is the less-than (`<`) or greater-than (`>`) operator.

**Example Payload:**
`' OR 1 < 2`

**Rigorous Reasoning:**
1.  **Tautology Construction**: The expression `1 < 2` is mathematically and logically always true.
2.  **Query Modification**: Assuming the vulnerable query is `SELECT * FROM Users WHERE username = 'USER_INPUT'`, injecting `' OR 1 < 2` results in:
    `SELECT * FROM Users WHERE username = '' OR 1 < 2 ...`
3.  **Evaluation**: The SQL engine evaluates the `WHERE` clause. The first part (`username = ''`) is checked. However, the second part (`1 < 2`) evaluates to `TRUE`.
4.  **Logic Operator**: The `OR` operator returns `TRUE` if at least one operand is `TRUE`. Consequently, the entire `WHERE` condition is satisfied for every row in the table.
5.  **Conclusion**: This causes the database to return all records, bypassing the intended authentication or filtering logic, entirely without the use of the `=` symbol.

Other alternatives include `IS NOT NULL` or `LIKE`, but `<` is the most direct arithmetic equivalent for bypassing a strict equality check.

I'll format this concisely for the markdown file.

One detail: `1<2` vs `' OR 1<2`.
The prompt says "checks for the equals sign in the input".
So `' OR 1<2` contains `1<2`, no `=`.
It works.

I will write the final response based on this thought process.
