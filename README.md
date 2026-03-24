# Student Feedback Registration Form – DevOps Assignment

## Project Structure

```
StudentFeedbackProject/
├── index.html          ← HTML form (Sub Task 1)
├── style.css           ← External CSS (Sub Task 2)
├── requirements.txt    ← Python dependencies
├── Jenkinsfile         ← Jenkins pipeline (Sub Task 5)
└── tests/
    └── test_feedback_form.py  ← Selenium tests (Sub Task 4)
```

---

## Sub Tasks Covered

| Sub Task | Technology | File |
|----------|-----------|------|
| 1 | HTML Form | index.html |
| 2 | CSS (Internal + External) | index.html (internal) + style.css (external) |
| 3 | JavaScript Validation | index.html (`<script>` block) |
| 4 | Selenium Test Cases | tests/test_feedback_form.py |
| 5 | Jenkins Pipeline | Jenkinsfile |

---

## Running the Form

Simply open `index.html` in any modern web browser.

---

## Running Selenium Tests

### Prerequisites
- Python 3.8+
- Google Chrome browser
- ChromeDriver matching your Chrome version ([download](https://chromedriver.chromium.org/))

### Steps

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run tests
python -m pytest tests/ -v
```

### Test Cases

| Test | Description |
|------|-------------|
| TC-01 | Page opens successfully |
| TC-02 | Valid data → success banner appears |
| TC-03 | Blank form → all error messages shown |
| TC-04 | Invalid email format → email error shown |
| TC-05 | Invalid mobile number → mobile error shown |
| TC-06 | Department dropdown selection works |
| TC-07 | Submit button triggers validation |
| TC-08 | Reset button clears all fields |

---

## Jenkins Setup (Sub Task 5)

1. **Install Jenkins** from [jenkins.io](https://www.jenkins.io/download/)
2. **Create a new Pipeline job** in Jenkins
3. **Connect your GitHub repo** or point to this project folder
4. **Set pipeline definition** to "Pipeline script from SCM" and select `Jenkinsfile`
5. **Click Build Now** to execute
6. View results in the **Console Output** and **Test Results** tab

---

## Form Validation Rules

- **Student Name** – must not be empty
- **Email** – must match `user@domain.com` format
- **Mobile Number** – exactly 10 digits
- **Department** – must select an option
- **Gender** – at least one radio button selected
- **Feedback Comments** – not blank, minimum 10 words
