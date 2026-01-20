\# Blynk Cloud Web Automation: QA Test Suite



\*\*Author:\*\* Masha Tyshchenko (@mashati)  

\*\*Scope:\*\* End-to-end UI automation for \[blynk.cloud](https://blynk.cloud/dashboard/login) – no hardware needed



---



\## Repository Structure



```

/scripts/          # Automated Selenium test scripts

/videos/           # Screenshots \& video demo evidence

README.md          # This file

```



---



\## Test Cases



\### 1. Login Form Automation



\- Script: \[`scripts/test\_blynk\_login.py`](scripts/test\_blynk\_login.py)

\- \*\*What it tests:\*\*  

&nbsp; - Opens Blynk Cloud login page

&nbsp; - Fills email \& password fields using order and type (not name/id/label)

&nbsp; - Clicks "Log In" button

\- \*\*Why?\*\*  

&nbsp; - Blynk intentionally hides input `name` attributes from Selenium/automation for anti-bot, requiring robust selectors.

\- \*\*Evidence:\*\*  

&nbsp; !\[Login page filled \& HTML](videos/1\\ Log\\ in\\ .png)  

&nbsp; !\[Clean login](videos/login\_screen.png)  

&nbsp; !\[Login error](videos/login\_error.png)



---



\### 2. Forgot Password Flow Automation



\- Script: \[`scripts/test\_blynk\_forgot\_password.py`](scripts/test\_blynk\_forgot\_password.py)

\- \*\*What it tests:\*\*  

&nbsp; - Opens login page

&nbsp; - Clicks "Forgot password?" link

&nbsp; - Waits for `/dashboard/forgot-pass` to load

&nbsp; - Fills email field in reset form (by visible order, not attribute)

\- \*\*Evidence:\*\*  

&nbsp; !\[Forgot password HTML](videos/2\\ Forgot\\ password.png)  

&nbsp; !\[Forgot password error](videos/forgot\_password\_error.png)



---



\## Automation Findings, Obstacles, and Decisions



\- \*\*DOM Obfuscation:\*\*  

&nbsp; - `name` and other attributes are not present for automation clients (see inspection screenshots)

&nbsp; - Standard Selenium selectors like `By.NAME` \*\*do not work\*\*

\- \*\*Workarounds:\*\*  

&nbsp; - Find fields by:

&nbsp;   - Input `type` (email/password where possible)

&nbsp;   - \*Order\*: First visible input = email, second = password, reset form = only input

&nbsp; - "Log In" and "Submit" buttons targeted by visible `<span>` text, not by class or id

\- \*\*Result:\*\*  

&nbsp; This resilient, order-based strategy works on modern, anti-bot forms.



---



\## How to Run (fresh setup)



1\. Clone this repo and open a terminal in your project folder

2\. Ensure you have \*\*Python 3\*\* and \*\*Google Chrome\*\* installed

3\. Download \[ChromeDriver](https://sites.google.com/chromium.org/driver/) for your Chrome version, save as `chromedriver.exe` in project root

4\. Install Selenium package:

&nbsp;   ```sh

&nbsp;   pip install selenium

&nbsp;   ```

5\. Run any script, for example:

&nbsp;   ```sh

&nbsp;   python scripts/test\_blynk\_login.py

&nbsp;   python scripts/test\_blynk\_forgot\_password.py

&nbsp;   ```



---



\## Issues \& Recommendations



\- Login and reset forms are \*\*not test automation friendly\*\* due to obfuscated field names.

\- Recommend adding `data-testid` or stable attributes for QA if robust E2E coverage desired.

\- Workarounds have been documented and proven with evidence in this repo.



---



\## Evidence (Screenshots)



\### Login Form \& HTML  

!\[Login HTML](videos/1 Log in .png)



\### Login Page (no error)  

!\[Login page filled](videos/login\_screen.png)



\### Login Error  

!\[Login error](videos/login\_error.png)



\### Forgot Password Button \& HTML  

!\[Forgot password](videos/2 Forgot password.png)



\### Forgot Password Error  

!\[Forgot password error](videos/forgot\_password\_error.png)



---



\## Contributors



\- Masha Tyshchenko (@mashati)



---



\## For Maintainers



\- Please see `/scripts/` for all automation code, and `/videos/` for step-by-step evidence.

\- All anti-bot measures, workarounds, and suggestions are documented and ready to transfer to the next QA.



---



\## References



\- \[Selenium Python docs](https://selenium-python.readthedocs.io/)

\- \[Blynk Cloud](https://blynk.cloud/)

\- \[ChromeDriver Download](https://sites.google.com/chromium.org/driver/)

