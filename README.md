\# Blynk Cloud Web Automation: QA Test Suite



\*\*Author:\*\* Masha Tyshchenko (@mashati)  

\*\*Scope:\*\* Automated UI tests for \[blynk.cloud](https://blynk.cloud/dashboard/login) – no hardware required



---



\## Repository Structure



```

/scripts/       # Automated Selenium test scripts

/videos/        # Screenshots for evidence

README.md       # Project summary and instructions

```



---



\## Test Cases



\### 1. Login Form Automation



\- Script: \[`scripts/test\_blynk\_login.py`](scripts/test\_blynk\_login.py)

\- \*\*What it does:\*\*  

&nbsp; - Opens the login page

&nbsp; - Fills email \& password fields using visible order (not name/id)

&nbsp; - Clicks "Log In" button

\- \*\*Why:\*\*  

&nbsp; - Blynk's form intentionally hides `name` attributes from automation clients, requiring robust selectors.

\- \*\*Evidence:\*\*  

&nbsp; !\[Login page and HTML](videos/1%20Log%20in%20.png)



---



\### 2. Forgot Password Flow Automation



\- Script: \[`scripts/test\_blynk\_forgot\_password.py`](scripts/test\_blynk\_forgot\_password.py)

\- \*\*What it does:\*\*  

&nbsp; - Opens login

&nbsp; - Clicks "Forgot password?" link

&nbsp; - Waits for `/dashboard/forgot-pass`

&nbsp; - Fills email field in reset form (by visible order)

\- \*\*Evidence:\*\*  

&nbsp; !\[Forgot password page \& HTML](videos/2%20Forgot%20password.png)



---



\## Automation Challenges \& Solutions



\- \*\*DOM Obfuscation:\*\*  

&nbsp; - Critical input attributes (`name`/`id`) not visible for Selenium/browser automation.

&nbsp; - Standard selectors (`By.NAME`, `By.ID`) do not work.

\- \*\*Workaround:\*\*  

&nbsp; - Locate fields by `type` (email/password) and visible element order.

&nbsp; - Buttons located by visible text (e.g., “Log In”, “Submit”).

\- \*\*Result:\*\*  

&nbsp; - Order-based, user-like UI automation works across both flows.



---



\## How to Run



1\. Clone this repository

2\. Ensure you have \*\*Python 3\*\* and \*\*Google Chrome\*\*

3\. Download \[ChromeDriver](https://sites.google.com/chromium.org/driver/) (matching your Chrome version), save as `chromedriver.exe` in the repo root

4\. Install Selenium:

&nbsp;   ```sh

&nbsp;   pip install selenium

&nbsp;   ```

5\. Run scripts from the terminal:

&nbsp;   ```sh

&nbsp;   python scripts/test\_blynk\_login.py

&nbsp;   python scripts/test\_blynk\_forgot\_password.py

&nbsp;   ```



---



\## Recommendations



\- Add `data-testid` or stable attributes to important inputs for better automation and QA reliability.



---



\## Evidence



\- !\[Login page and HTML](videos/1%20Log%20in%20.png)

\- !\[Forgot password page \& HTML](videos/2%20Forgot%20password.png)



---



\## Contributor



\- Masha Tyshchenko (@mashati)



---



\## References



\- \[Selenium Python docs](https://selenium-python.readthedocs.io/)

\- \[Blynk Cloud](https://blynk.cloud/)

\- \[ChromeDriver](https://sites.google.com/chromium.org/driver/)

