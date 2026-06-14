# 🐶 TinDog Swiping Bot

An automated Selenium bot that logs into the TinDog website and automatically swipes right on dogs.

This project is based on a mock version of Tinder, where instead of matching with people, you match with dogs. The bot handles login, browser permissions, popups, and repeatedly likes dogs without manual interaction.

---

## 🚀 Features

✅ Automated login process

✅ Handles multiple browser windows

✅ Automatically grants website permissions

✅ Auto-swipes dogs by pressing the Like button

✅ Detects and dismisses match popups

✅ Uses Selenium waits for improved reliability

✅ Retry mechanism for intercepted clicks and temporary failures

✅ Persistent Chrome profile support

---

## 🧠 How It Works

1. Opens the TinDog website.
2. Logs in using your Facebark account credentials.
3. Switches between browser windows during authentication.
4. Accepts required permissions:

   * Location access
   * Notifications
   * Cookies
5. Searches for available dog profiles.
6. Clicks the Like button automatically.
7. Detects matches and closes match popups.
8. Continues swiping until the configured limit is reached.

---

## 📸 Screenshots

### Tindog Web Page

![img.png](img.png)

### Dog Profile Feed

![img_1.png](img_1.png)

### Match Popup

![img_2.png](img_2.png)

---

## 🛠 Technologies Used

* Python
* Selenium WebDriver
* ChromeDriver
* python-dotenv

---

## 📂 Project Structure

```text
tindog-swiping-bot/
│
├── main.py
├── .env
├── .gitignore
├── README.md
└── chrome_profile/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Mohammad-Riaz/tindog-swiping-bot.git
cd tindog-swiping-bot
```

### 2. Install Dependencies

```bash
pip install selenium python-dotenv
```

### 3. Create a .env File

```env
ACCOUNT_EMAIL=your_email_here
ACCOUNT_PASSWORD=your_password_here
```

### 4. Run the Script

```bash
python main.py
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```env
ACCOUNT_EMAIL=your_email_here
ACCOUNT_PASSWORD=your_password_here
```

---

## 🧩 Reliability Features

### WebDriverWait

The project uses explicit waits instead of relying entirely on `time.sleep()`.

Example:

```python
wait.until(
    ec.element_to_be_clickable((By.ID, "login-button"))
)
```

### Retry System

If Selenium encounters a temporary click interception, the action is automatically retried.

```python
retry(press_like, description="repressing the like button")
```

This improves stability when popups or animations interfere with clicking.

---

## 📈 Future Improvements

* Unlimited swiping mode
* Better popup detection
* Statistics dashboard
* Automatic screenshots of matches
* Configurable swipe limits
* Headless browser support

---

## 🎯 Summary

This project demonstrates practical browser automation using Selenium. It combines explicit waits, retry logic, window handling, popup management, and automated user interactions to create a fully automated TinDog swiping bot.
