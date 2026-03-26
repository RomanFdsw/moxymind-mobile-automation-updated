# Mobile Automation Test (Appium + Pytest)

This project demonstrates a basic mobile automation framework using Appium, Pytest, and Page Object Model.

## Tech Stack

- Python  
- Appium (XCUITest)  
- Pytest  
- Selenium (for waits)  
- Allure (reporting)  

---

## Setup

### 1. Clone repository

git clone <your_repo_url>  
cd <project_folder>  

### 2. Create virtual environment

python3 -m venv venv  
source venv/bin/activate  

### 3. Install dependencies

pip install -r requirements.txt  

---

## Configuration

Create `.env` file in the root of the project:

PLATFORM_NAME=iOS  
AUTOMATION_NAME=XCUITest  
DEVICE_NAME=iPhone 15 Pro  
PLATFORM_VERSION=17.5  
BUNDLE_ID=com.apple.Preferences  
APPIUM_URL=http://127.0.0.1:4723  

---

## Running tests

### 1. Start Appium server

appium  

### 2. Run tests

pytest -v tests/test_settings.py  

---

## Project Structure

drivers/        → driver initialization  
pages/          → Page Objects  
tests/          → test cases  
conftest.py     → pytest fixtures  

---
## Improvements based on feedback

The solution was updated to address the feedback points directly.

### 1. Page-source checks → element-based assertions

**Feedback:**  
Replace page-source substring checks with more robust assertions over specific elements and screen states.

**What was done:**  
All page-source based checks were removed and replaced with element-based validation.

Each screen now exposes an `is_opened()` method that verifies visibility of a specific UI element using explicit locators and `is_visible()`.

This ensures validation is tied to actual UI state instead of raw page content.

---

### 2. Configuration parameterization

**Feedback:**  
Make device/platform configuration parameterizable via environment variables or CLI options.

**What was done:**  
All driver configuration was moved from hardcoded values into environment variables using a `.env` file.

The driver setup now reads capabilities via `os.getenv()`, allowing flexible configuration without modifying source code.

---

### 3. Waits and screen transition stability

**Feedback:**  
Add more waits and improve handling during transitions between screens.

**What was done:**  
Explicit wait strategies were introduced in the BasePage layer:
- `presence_of_element` for locating elements
- `visibility_of_element` for interaction and validation

All interactions (`tap`) and screen validations now rely on these waits, improving stability during UI transitions.

---

### 4. Error handling

**Feedback:**  
Improve error handling during UI interactions.

**What was done:**  
Basic error handling was added to interaction methods (`tap`, `get_text`) to provide clearer failure messages when element interaction fails.

---

### 5. Appium knowledge and practical usage

**Feedback:**  
Deepen Appium knowledge (server, capabilities, real devices, parallel execution).

**What was done:**  
The framework was extended and structured to reflect correct usage of:
- Appium server connection via Remote WebDriver
- capability-based configuration (via XCUITestOptions)
- clear separation between driver setup, Page Objects, and tests

Further topics such as real device setup and parallel execution are acknowledged and are being explored separately in practice.