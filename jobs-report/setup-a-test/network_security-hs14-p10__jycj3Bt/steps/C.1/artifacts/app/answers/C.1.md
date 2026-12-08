The check is performed only by a client-side script in Eve’s browser before the request is sent. Eve controls her browser, the page’s JavaScript, and the network request, so she can bypass the check entirely.

Concretely, Eve can:

1. **Disable JavaScript** before editing her profile. Then the validation script never runs, and the form submits the raw text to the server. If the server does not validate, the HTML is stored.

2. **Modify the page’s JavaScript or DOM** using the browser developer console. For example, she can remove the `submit` event listener, override the validation function so it always returns “valid,” or change the form’s `action` and submit it directly.

3. **Send the HTTP request manually** with `curl`, a proxy such as Burp Suite, or the developer tools. After logging in, Eve copies her session cookie and sends a `POST` request to the profile-update endpoint with a body containing the HTML payload, e.g.

   ```http
   POST /update_profile HTTP/1.1
   Host: lessfriendly.com
   Cookie: session=...
   Content-Type: application/x-www-form-urlencoded

   about_me=<script>alert(1)</script>
   ```

   The server receives exactly the content Eve sends; the client-side script is not involved.

4. **Intercept and modify the request** in a proxy. If the browser sends a request, Eve can replace the `about_me` parameter with HTML before it reaches the server, or use the proxy’s “repeater” feature to send a crafted request directly.

The underlying reason is that client-side validation is not a security boundary: it only constrains honest users using the normal UI. Since Eve can bypass the UI and the script, the server must independently validate or sanitize the submitted content. Because `lessfriendly.com` apparently does not do so, any of the above methods lets Eve store HTML in her profile.
