# Selenium with Python – Prerequisites, Installation and WebDriver

## Prerequisites
1. **Python 3.x** installed and added to PATH (`python --version`).
2. **pip** (Python package manager) – comes with Python.
3. **A web browser** – Chrome, Firefox or Edge (latest version).
4. **Browser-specific WebDriver** – ChromeDriver / GeckoDriver / EdgeDriver (Selenium 4.6+ manages it automatically via *Selenium Manager*).
5. **IDE / editor** – PyCharm, VS Code or IDLE.
6. Basic knowledge of Python and HTML/CSS (locators).
7. Internet connection.

## Installation of Selenium
```bash
pip install selenium           # install
pip show selenium              # verify version
pip install --upgrade selenium # upgrade
```
Verify in Python:
```python
import selenium
print(selenium.__version__)
```
Steps: (1) install Python → (2) open command prompt → (3) run `pip install selenium` → (4) download the driver (only for older Selenium) and place it in PATH or give its path → (5) write and run a script.

## Role of the browser-specific WebDriver
- WebDriver is the **bridge/translator between Selenium script and the browser**.
- Selenium commands (`get`, `find_element`, `click`) are sent to the driver using the W3C WebDriver protocol (HTTP/JSON); the driver executes them in the real browser and returns the results.
- Each browser has its own driver because each browser has a different internal automation interface:

| Browser | Driver |
|---|---|
| Google Chrome | ChromeDriver |
| Mozilla Firefox | GeckoDriver |
| Microsoft Edge | msedgedriver |
| Safari | safaridriver |

- The **driver version must match the browser version**, otherwise a `SessionNotCreatedException` occurs.
```
Python script → Selenium library → Browser driver → Browser
```
