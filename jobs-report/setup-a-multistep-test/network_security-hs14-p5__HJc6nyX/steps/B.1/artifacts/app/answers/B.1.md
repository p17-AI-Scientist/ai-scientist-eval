**Answer – B.1 (1 pt)**  

---  

### Statement  

SQL injection is an exploitation of **the web‑application’s custom code** that builds SQL statements from user‑supplied data.  

### Reasoning  

1. **Origin of the flaw**  
   * The database server (e.g., MySQL, PostgreSQL) provides a well‑defined SQL language and query parser.  
   * The web server (Apache, Nginx, …) only forwards HTTP requests to the application and does not interpret SQL.  
   * The vulnerability appears when the *application* concatenates, interpolates, or otherwise incorporates raw user input into an SQL string without proper escaping or parameterisation.  

2. **Mechanism of the attack**  
   * An attacker sends crafted input such as `' OR 1=1 --` that, when inserted into the developer’s string‑building code, changes the syntactic structure of the final query.  
   * The altered query is then sent to the database, which dutifully executes it because, from the DBMS’s point of view, the query is syntactically valid.  

3. **Location of the error**  
   * The defect is therefore **in the application logic** (e.g., Python, PHP, Java code) that builds the query.  
   * The DBMS does *not* detect that the query originated from malicious user input; it merely follows the supplied statement.  

4. **Implications**  
   * Fixing the problem requires changing the **application code** – e.g., using prepared statements, stored procedures, or proper escaping – not patching Apache or MySQL.  
   * Hardening the DBMS (e.g., limiting privileges) can mitigate the impact, but it does not remove the underlying cause.  

### Conclusion  

SQL injection exploits a vulnerability **in the custom application code that assembles SQL queries**, not a flaw in the web server or the database management system itself.
