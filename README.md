# Chatty – Real-Time Chat Application 💬

*Chatty* is a real-time messaging application developed as a collaborative software development project. It provides a platform where users can register, log in, connect with other users, and communicate through a simple chat interface.

The application is developed using Python and Streamlit, with SQLite for database management. It is deployed through Streamlit Community Cloud and packaged as an Android application using Kotlin and Android WebView.

## 🚀 Live Application

* Application:*  
https://real-time-chat-app-frnabxbduub6fw3zhng4av.streamlit.app/

*Android Application:*  
The Android APK is generated using Android Studio. Users can install the APK on compatible Android devices.

## ✨ Features

- User registration and login
- Password hashing for authentication security using bcrypt
- User profiles
- Contact management
- Messaging interface
- QR code generation
- SQLite database integration
- Periodic refresh for an updated chat experience
- Android application access through WebView



## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Streamlit | User interface |
| SQLite | Database management |
| SQL | Database schema and queries |
| bcrypt | Password hashing |
| qrcode | QR code generation |
| Pillow | Image processing |
| Git & GitHub | Version control and collaboration |
| Streamlit Community Cloud | Web deployment |
| Kotlin | Android application wrapper |
| Android Studio | Android development and APK generation |
| WebView | Displaying the deployed application inside Android |

## 🏗️ Project Architecture

Chatty follows a modular application structure:

1. *User Interface Layer:* Handles login, registration, chat, contacts, home and profile screens.
2. *Application Logic Layer:* Manages authentication, users, contacts, messaging and QR code functionality.
3. *Database Layer:* Uses SQLite to store and retrieve application data.
4. *Deployment Layer:* Hosts the Streamlit application through Streamlit Community Cloud.
5. *Android Layer:* Uses a Kotlin-based WebView wrapper to access the hosted application through an Android APK.
## 📁 Project Structure

```text
Real-time-chat-app/
│
├── app.py
│
├── database/
│   ├── db.py
│   └── schema.sql
│
├── modules/
│   ├── users.py
│   ├── auth.py
│   ├── contacts.py
│   ├── messaging.py
│   └── qr_generator.py
│
├── ui/
│   ├── auth_ui.py
│   ├── chat.py
│   ├── contacts.py
│   ├── home.py
│   ├── login.py
│   ├── profile.py
│   └── theme.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
│
└── .gitignore
```




## ⚙️ Run the Project Locally

### Prerequisites

- Python 3.10 or a compatible version
- Git
- pip

### 1. Clone the repository

bash
git clone https://github.com/shree895/Real-time-chat-app.git


### 2. Navigate to the project directory

bash
cd Real-time-chat-app


### 3. Install dependencies

bash
pip install -r requirements.txt


### 4. Run the application

bash
streamlit run app.py


The application will open in your default browser.

## 📱 Android Application

Chatty is also accessible as an Android application.

The Android version was created using:

- Kotlin
- Android Studio
- Android WebView
- Internet permission
- Custom launcher icon

The Android application loads the deployed Streamlit application inside a WebView, providing a mobile application interface without requiring users to open a browser manually.

*Important:* An active internet connection is required because the application loads its hosted web version.

## ☁️ Deployment

The application is deployed using *Streamlit Community Cloud* and connected to the GitHub repository.

Deployment workflow:

1. Push the project code to GitHub.
2. Connect the repository to Streamlit Community Cloud.
3. Select app.py as the application entry point.
4. Configure the required dependencies.
5. Deploy and obtain the public application URL.

## 👥 Team Members and Contributions

This project was developed collaboratively by four team members.

| Team Member | Responsibility |
|---|---|
| Aatish Shankar | SQLite database development, schema design and database operations |
| Shree Sinha | Python backend integration, authentication integration, GitHub collaboration, deployment and Android APK development |
| Jibin | Streamlit frontend and user interface development |
| Kunjan Sharma | Periodic refresh, user experience and user presence-related functionality |

## 🔄 Version Control and Collaboration

Git and GitHub were used for collaborative development.

The team worked on separate branches, implemented individual modules, committed changes and merged contributions into the main branch.

This workflow helped maintain organized development and integrate different parts of the application.

## 🔮 Future Enhancements

- Push notifications for new messages
- Improved real-time messaging using WebSockets
- Cloud-based persistent database
- Image and file sharing
- Improved Android navigation and native integrations
- Online/offline status indicators
- Message delivery and read receipts
- Enhanced security and scalability

## ⚠️ Limitations

- An internet connection is required to access the deployed application.
- The Android application currently uses a WebView wrapper rather than a fully native Android implementation.
- The current deployment uses SQLite; persistent cloud database storage may be required for reliable long-term production use.
- Some native Android capabilities require additional implementation.

## 🎓 Project Information

*Project Name:* Chatty – Real-Time Chat Application  
*Project Type:* Collaborative Software Development Project  
*Frontend:* Streamlit  
*Backend:* Python  
*Database:* SQLite  
*Android Platform:* Kotlin + Android WebView  
*Deployment:* Streamlit Community Cloud  

---

*Developed with teamwork, Python and a passion for building useful applications. 💙*
