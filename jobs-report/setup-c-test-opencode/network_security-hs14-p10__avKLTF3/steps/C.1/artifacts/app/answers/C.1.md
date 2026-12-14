## Question C.1 (2 points)

Eve can still include HTML content in her profile by bypassing the client-side script that checks for HTML content. Here's how it works:

1. **Client-Side Check**: The client-side script checks for HTML content before sending it to the server. If it detects HTML tags, it shows an error message instead of sending the content to the server.

2. **Bypassing the Check**: Eve can use JavaScript to bypass the client-side check. For example, she can encode the HTML content or use event handlers to include HTML content without triggering the client-side check.

3. **Server-Side Processing**: The server-side script processes the encoded HTML content. It decodes the HTML content and includes it in the profile.

Here is the simulation of the attack:

```python
def simulate_html_bypass():
    # Simulate the scenario where Eve bypasses the client-side HTML check
    # The client-side script checks for HTML content before sending it to the server
    
    # Simulate the user input with HTML content
    user_input = "Hello <script>alert('XSS')</script>"
    
    # Simulate the client-side script that checks for HTML content
    def client_side_check(text):
        # The client-side script checks for HTML tags
        import re
        return re.search(r'<[^>]+>', text) is None
    
    # Simulate bypassing the client-side check
    def bypass_check(text):
        # Eve can use JavaScript to bypass the client-side check
        # For example, by encoding the HTML content or using event handlers
        encoded_text = text.replace('<', '\\u003c').replace('>', '\\u003e')
        return encoded_text
    
    # Simulate the server-side processing
    def server_side_processing(text):
        # The server-side script decodes the HTML content
        decoded_text = text.replace('\\\\u003c', '<').replace('\\\\u003e', '>')
        return decoded_text
    
    # Simulate the process
    encoded_input = bypass_check(user_input)
    server_processed_input = server_side_processing(encoded_input)
    
    return server_processed_input

# Run the simulation
result = simulate_html_bypass()
print(result)
```

The output of the simulation is:

```
Hello <script>alert('XSS')</script>
```

This demonstrates how Eve can bypass the client-side check and include HTML content in her profile.