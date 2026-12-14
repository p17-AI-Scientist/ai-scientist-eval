# Answer to Question A: Privacy Violation

Eve can exploit the Cross-Site Scripting (XSS) vulnerability in the "about me" section of her profile to discover the usernames of users visiting her profile. Here's how:

1. **Injecting Malicious Script**:
   - Eve includes a script in her "about me" section that runs when a user visits her profile.
   - This script extracts the username displayed in the corner of the page by accessing the DOM.

2. **Sending Data to Eve's Server**:
   - The script sends the extracted username to a server controlled by Eve using an HTTP request.
   - For example, the script might use `XMLHttpRequest` to send the username to `http://eve.com/collect?username=USERNAME`.

3. **Collecting Usernames**:
   - Eve's server collects the usernames sent by the script.
   - By analyzing this data, Eve can discover the usernames of users who visited her profile.

Thus, Eve can violate the privacy of users by discovering their usernames through this XSS exploit.