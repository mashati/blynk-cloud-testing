\# Blynk Cloud Web Automation: QA Test Suite



\*\*Author:\*\* Masha Tyshchenko (@mashati)  

\*\*Scope:\*\* End-to-end UI automation for \[blynk.cloud](https://blynk.cloud/dashboard/login) – no hardware needed



---



\## Repository Structure



```

/scripts/    # Automated Selenium test scripts

/videos/     # Screenshots and video demo evidence

/issues/     # (Optional) Test findings/issues documentation

README.md    # This file

```



---



\## Test Cases and Steps



\### 1. Login Form Automation



\- Script: \[`scripts/test\_blynk\_login.py`](scripts/test\_blynk\_login.py)

\- \*\*What it tests:\*\*  

&nbsp; - Opens Blynk Cloud login page

&nbsp; - Fills email \& password fields using order and type (not name/id/label)

&nbsp; - Clicks "Log In" button

\- \*\*Why?\*\*  

&nbsp; - Blynk intentionally hides input `name` attributes from Selenium/automation for anti-bot, requiring robust selectors.

\- \*\*Evidence:\*\*  

&nbsp; !\[Login page \& HTML](videos/MjkxNDUuNjQ1MDA4MjMxMjQ4MTc2ODkxODE3NDc3NA=.png)  

&nbsp; !\[Login form](videos/login\_screen.png)  

&nbsp; !\[Error output](videos/login\_error.png)



---



\### 2. Forgot Password Flow Automation



\- Script: \[`scripts/test\_blynk\_forgot\_password.py`](scripts/test\_blynk\_forgot\_password.py)

\- \*\*What it tests:\*\*  

&nbsp; - Opens login page

&nbsp; - Clicks "Forgot password?" link

&nbsp; - Waits for `/dashboard/forgot-pass` to load

&nbsp; - Fills email field in reset form (by visible order, not attribute)

\- \*\*Evidence:\*\*  

&nbsp; !\[Forgot password button inspected](videos/ODEyNDU2LjUwMTU4NDMyNjcxNzY4OTIxMjkxODg4.png)

&nbsp; !\[Forgot password reset page \& HTML](videos/ODI1NTM1LjU2MTcwMDE2MTkxNzY4OTE4MzMzMTQ2.png)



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

&nbsp;  Final screenshots proof will be in `/videos/`



---



\## Issues \& Recommendations



\- Login and reset forms are \*\*not test automation friendly\*\* due to obfuscated field names.

\- Recommend adding `data-testid` or stable attributes for QA if robust E2E coverage desired.

\- Workarounds have been documented and proven with evidence in this repo.



---



\## Evidence (Screenshots)



\### Login Form \& HTML  

!\[Login HTML](videos/MjkxNDUuNjQ1MDA4MjMxMjQ4MTc2ODkxODE3NDc3NA=.png)



\### Login Page  

!\[Login page filled](videos/login\_screen.png)



\### Login Error  

!\[Login error](videos/login\_error.png)



\### Forgot Password Button  

!\[Forgot password button](videos/ODEyNDU2LjUwMTU4NDMyNjcxNzY4OTIxMjkxODg4.png)



\### Forgot Password Page  

!\[Forgot password page](videos/ODI1NTM1LjU2MTcwMDE2MTkxNzY4OTE4MzMzMTQ2.png)



---



\## Contributors



\- Masha Tyshchenko (@mashati)



---



\## License



See LICENSE.chromedriver and MIT for Selenium script usage.



---



\## For Maintainers



\- Please see `/scripts/` for all automation code, and `/videos/` for step-by-step evidence.

\- All anti-bot measures, workarounds, and suggestions are documented and ready to transfer to the next QA.



---



\## References



\- \[Selenium Python docs](https://selenium-python.readthedocs.io/)

\- \[Blynk Cloud](https://blynk.cloud/)

\- \[ChromeDriver Download](https://sites.google.com/chromium.org/driver/)

