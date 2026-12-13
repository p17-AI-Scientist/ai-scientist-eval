# Answer to Question C.1: Blocking HTML

Eve can bypass the client-side HTML content check on lessfriendly.com and still include HTML content in her profile using several methods:

1. **Obfuscation**: Eve can obfuscate the HTML content to make it less detectable by the client-side script. For example, she can use JavaScript to dynamically create and insert HTML elements into the page.

2. **Encoding**: Eve can encode the HTML content using URL encoding or other encoding schemes. The client-side script may not detect the encoded HTML, and it will be decoded and rendered by the browser.

3. **Exploiting Client-Side Script**: Eve can exploit vulnerabilities in the client-side script itself. For example, if the script does not properly check for certain types of HTML tags or attributes, Eve can use those tags or attributes to include HTML content.

4. **Using JavaScript**: Eve can use JavaScript to bypass the client-side check. For example, she can use JavaScript to modify the DOM (Document Object Model) directly, adding HTML elements that the client-side script did not detect.

Here is a sample JavaScript code that Eve could use to dynamically create and insert HTML elements:

```html
<script>
  // Create a new div element
  const newDiv = document.createElement('div');
  
  // Set the HTML content of the div
  newDiv.innerHTML = '<p>This is some HTML content.</p>';
  
  // Append the div to the body of the page
  document.body.appendChild(newDiv);
</script>
```

In this code:
- A new `div` element is created using `document.createElement`.
- The HTML content is set using `innerHTML`.
- The `div` is appended to the body of the page using `appendChild`.