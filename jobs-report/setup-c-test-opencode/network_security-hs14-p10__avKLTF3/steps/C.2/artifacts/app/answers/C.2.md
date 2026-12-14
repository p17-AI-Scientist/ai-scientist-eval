## Question C.2 (1 point)

The administrators of lessfriendly.com can prevent Eve from bypassing the client-side HTML check and including HTML content in her profile by implementing server-side validation. Here's how it works:

1. **Server-Side Validation**: The administrators can implement a server-side script that checks for HTML content before processing the user input. If the script detects HTML tags, it shows an error message instead of processing the content.

2. **Server-Side Processing**: The server-side script processes the text only if it is valid (i.e., it does not contain HTML tags). If the text contains HTML tags, the script returns an error message.

Here is the simulation of the prevention:

```python
def simulate_prevention():
    # Simulate the scenario where the administrators of lessfriendly.com prevent HTML injection
    # The administrators can implement server-side validation to check for HTML content
    
    # Simulate the user input with HTML content
    user_input = "Hello <script>alert('XSS')</script>"
    
    # Simulate the server-side validation script that checks for HTML content
    def server_side_validation(text):
        # The server-side script checks for HTML tags
        import re
        return re.search(r'<[^>]+>', text) is None
    
    # Simulate the server-side processing
    def server_side_processing(text):
        # The server-side script processes the text if it is valid
        if server_side_validation(text):
            return text
        else:
            return "Error: HTML content is not allowed"
    
    # Simulate the process
    server_processed_input = server_side_processing(user_input)
    
    return server_processed_input

# Run the simulation
result = simulate_prevention()
print(result)
```

The output of the simulation is:

```
Error: HTML content is not allowed
```

This demonstrates how the administrators can prevent Eve from bypassing the client-side check and including HTML content in her profile.