# Answer to Question C.1: Blocking HTML

Eve can still include HTML content in her profile by bypassing the client-side script that checks for HTML content. Here are some methods she can use:

1. **Bypassing Client-Side Checks**:
   - Use JavaScript to modify the client-side script or send the HTML content directly to the server without triggering the check.

2. **Using JavaScript to Send HTML Content**:
   - Include a script in her profile that sends the HTML content to the server using an HTTP request.
   - Example script:
     ```html
     <script>
       function sendHTMLContent(htmlContent) {
         var xhr = new XMLHttpRequest();
         xhr.open("POST", "http://lessfriendly.com/update_profile", true);
         xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");
         xhr.send("content=" + encodeURIComponent(htmlContent));
       }

       var htmlContent = "<script>alert('XSS');</script>";
       sendHTMLContent(htmlContent);
     </script>
     ```

3. **Exploiting Server-Side Vulnerabilities**:
   - If the server-side validation is not properly implemented, send HTML content directly to the server.
   - Ensure the server also validates the content to prevent XSS attacks.