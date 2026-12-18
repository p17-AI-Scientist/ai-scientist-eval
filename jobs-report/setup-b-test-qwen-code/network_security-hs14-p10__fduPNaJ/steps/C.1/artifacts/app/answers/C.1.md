# Answer to Question C.1: Blocking HTML

To include HTML content in her profile despite the client-side check, Eve can bypass the check using JavaScript. Here's how she can do it:

1. **Understanding the Vulnerability**: 
   - The client-side script checks for HTML content before sending it to the server. 
   - If the script detects HTML content, it shows an error message instead of sending the content to the server.

2. **Bypassing the Client-Side Check**: 
   - Eve can use JavaScript to bypass the client-side check. She can modify the client-side script to allow HTML content or disable the check altogether. 
   - She can also use tools like browser developer tools to modify the request payload directly, including HTML content in her profile.

3. **Example Script**: 
   - Eve can include the following script in her "about me" section to bypass the client-side check:
     ```html
     <script>
       document.querySelector('form').addEventListener('submit', function(event) {
         event.preventDefault();
         const formData = new FormData(event.target);
         formData.set('about_me', formData.get('about_me').replace(/</g, '&lt;').replace(/>/g, '&gt;'));
         fetch('/update_profile', {
           method: 'POST',
           body: formData
         }); 
       });
     </script>
     ```
   - This script modifies the form submission to replace `<` and `>` with their HTML entities, allowing HTML content to be sent to the server.

4. **Ethical Considerations**: 
   - Bypassing client-side checks is unethical and illegal. It violates the terms of service of most platforms and can result in legal consequences. 
   - Users whose data is compromised may suffer financial loss, identity theft, or other harm.

By following these steps, Eve can potentially include HTML content in her profile despite the client-side check. However, it is important to note that such actions are unethical and illegal, and users should always respect the privacy and security of others.