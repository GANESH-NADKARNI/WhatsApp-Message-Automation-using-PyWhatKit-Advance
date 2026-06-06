# 💬 WhatsApp Message Automation using PyWhatKit Advance

A simple Python automation script that sends scheduled WhatsApp messages using the PyWhatKit library.

The program automatically opens WhatsApp Web, waits for the scheduled time, and sends the specified message to the selected phone number.

---

## ✨ Features

* Send WhatsApp messages automatically
* Schedule messages for a specific time
* Uses WhatsApp Web
* Simple and beginner-friendly
* No WhatsApp Business API required

---

## 📂 Project Structure

```text
WhatsApp-Automation/
└── whatsapp_sender.py
```

---

## 🛠️ Technologies Used

* Python 3
* PyWhatKit
* WhatsApp Web

---

## 📦 Installation

Install the required package:

```bash
pip install pywhatkit
```

---

## ▶️ Usage

Update the following variables:

```python
phone_number = "+911234567890"
message = "Hello! This is a test message sent using pywhatkit."
hour = 17
minute = 7
```

Run:

```bash
python whatsapp_sender.py
```

The script will:

1. Open WhatsApp Web in your browser.
2. Navigate to the specified contact.
3. Wait until the scheduled time.
4. Send the message automatically.

---

## Example

```python
phone_number = "+911234567890"
message = "Meeting starts in 10 minutes."
hour = 18
minute = 30
```

---

## ⚠️ Requirements

* Internet connection
* Logged into WhatsApp Web
* Browser access enabled
* Valid phone number including country code

Example:

```text
+919876543210
```

---

## 📚 Concepts Demonstrated

* Python Automation
* Scheduling Tasks
* External Libraries
* Browser Automation
* WhatsApp Web Integration

---

## 🔮 Future Improvements

* Send messages to multiple contacts
* Send images and documents
* Read contacts from CSV files
* GUI using Tkinter
* Bulk messaging dashboard
* Message templates

---

## 👨‍💻 Author

Ganesh Nadkarni

A simple Python automation project demonstrating WhatsApp message scheduling using PyWhatKit.
