

### Answer to Question C.2

**Solution: Server-Side Validation**

To prevent the bypass described in Question C.1, the administrators must implement **server-side validation**.

**Reasoning:**
The vulnerability exploited in Question C.1 exists because the application relies on client-side JavaScript to enforce the "no HTML" policy. Client-side validation is inherently insecure because it runs in an environment controlled by the user (Eve), who can modify the code or bypass the browser entirely (e.g., by sending direct HTTP requests).

Therefore, the server must act as the trusted authority. To prevent the attack, the administrators must ensure that the server-side code independently inspects the data received in the request payload. If the input contains HTML tags or scripts, the server must reject the request, regardless of what the client claims.