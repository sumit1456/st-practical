# Expected console output
```
Message after submit : Received!
Current URL          : https://www.selenium.dev/selenium/web/submitted-form.html?my-text=Flight+Reservation+Test...
Screenshot saved as output_screenshot.png
```
Run the script on your machine; it creates **output_screenshot.png** in the working folder.
Copy that image into this folder and attach it with the program for submission.

| Method | Use |
|---|---|
| `find_element(By.NAME, "my-text")` | locate text box |
| `send_keys("...")` | type text |
| `find_element(By.CSS_SELECTOR, ...)` | locate button |
| `click()` | click button |
