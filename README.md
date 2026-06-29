# 📹 Email Webcam Object Detection

A Python-based computer vision application that uses a webcam to detect moving objects in real time. When motion is detected, the application captures an image, sends an email notification with the captured image attached, and automatically cleans up the saved images.

This project demonstrates real-time object detection using OpenCV, multithreading, image processing, and automated email notifications.

---

## 🚀 Features

* 🎥 Real-time webcam video capture
* 👀 Motion detection using frame differencing
* 🖼️ Automatically captures images when movement is detected
* 📧 Sends email notifications with image attachments
* ⚡ Uses multithreading for smoother performance
* 🧹 Automatically deletes captured images after processing
* 💻 Lightweight and easy to run

---

## 📂 Project Structure

```
Email-Webcam-Object-Detection/
│
├── main.py                 # Main application
├── emailing.py             # Email sending module
├── images/                 # Stores captured images temporarily
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── .gitignore              # Ignored files
```

---

## 🛠️ Technologies Used

* Python 3
* OpenCV
* SMTP
* EmailMessage
* Threading
* Glob
* OS
* Imghdr

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Email-Webcam-Object-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd Email-Webcam-Object-Detection
```

### 3. Create a Virtual Environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

Generate the dependency file using:

```bash
python -m pip freeze > requirements.txt
```

Example dependencies:

```text
opencv-python
```

---

## 📧 Email Configuration

Open **emailing.py** and replace the placeholders with your own Gmail credentials.

```python
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_RECEIVER = "receiver@gmail.com"
PASSWORD = "your_app_password"
```

### Gmail Setup

1. Enable Two-Factor Authentication on your Google account.
2. Generate an App Password.
3. Replace `PASSWORD` with the generated App Password.

> **Note:** Never use your actual Gmail password.

---

## 📁 Images Folder

Create a folder named:

```
images
```

The application temporarily stores captured images here before sending the email.

---

## ▶️ Running the Application

Start the application using:

```bash
python main.py
```

A webcam window will open.

* Motion is continuously monitored.
* When movement is detected:

  * An image is captured.
  * The image is attached to an email.
  * An email notification is sent.
  * Temporary images are removed automatically.

Press **Q** to stop the application.

---

## 🔄 Workflow

```
Webcam
   │
   ▼
Capture Video Frames
   │
   ▼
Convert to Grayscale
   │
   ▼
Gaussian Blur
   │
   ▼
Frame Difference
   │
   ▼
Threshold & Dilate
   │
   ▼
Find Contours
   │
   ▼
Motion Detected?
   │
 ┌─┴─────────────┐
 │               │
No             Yes
 │               │
 ▼               ▼
Continue    Save Image
                  │
                  ▼
          Send Email Alert
                  │
                  ▼
          Delete Saved Images
```

---

## 📚 Libraries Used

| Library       | Purpose                              |
| ------------- | ------------------------------------ |
| OpenCV        | Webcam access and image processing   |
| smtplib       | Sends email notifications            |
| email.message | Creates email with attachment        |
| threading     | Runs email sending in the background |
| glob          | Finds captured images                |
| os            | Deletes temporary files              |
| imghdr        | Detects image type                   |

---

## 📸 Example Output

```
Motion Detected...

Image Saved Successfully.

Sending Email...

Email Sent Successfully.

Cleaning Temporary Images...
```

---

## 🚀 Future Improvements

* Face detection using Haar Cascades
* Human detection using YOLO
* Object classification
* Video recording when motion is detected
* Telegram notifications
* Discord notifications
* Cloud image storage
* Email HTML templates
* Configuration using `.env`
* Docker support
* Logging system
* Deployment on Raspberry Pi

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Added new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Ashwin V**

GitHub: https://github.com/Ashwin16052002

LinkedIn: https://www.linkedin.com/in/ashwin-v-5124992a9/

---