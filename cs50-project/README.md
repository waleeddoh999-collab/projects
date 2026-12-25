# 📝 ToDoList Web Application

#### Video Demo: https://youtu.be/sPqc3zcAgOA

#### Description:

This project is a full-featured web-based ToDo List application built using Flask. It allows users to efficiently manage their daily tasks by providing features such as creating accounts, logging in, adding tasks, editing them, deleting them, and tracking their progress. The system is designed to help users stay organized and improve productivity by keeping all tasks in one place.

The application supports multiple users, meaning each user has their own private account and task list. Authentication is implemented to ensure data privacy, so users can only access their own tasks after logging in.

---

## ⚙️ Technologies Used

- Python (Flask)
- SQLite (Database)
- HTML5
- CSS3
- Bootstrap 5
- JavaScript (jQuery)

---

## 📌 Features

- 🔐 User registration and login system
- 👤 User profile page
- ➕ Add new tasks with details and deadlines
- ✏️ Edit existing tasks
- ❌ Delete tasks
- 📄 View task details page
- 🔍 Search for tasks
- ⏳ Track remaining time for tasks
- ⚠️ Highlight overdue tasks
- 🎨 Responsive UI using Bootstrap 5
- 🧾 Custom apology/error page

---

## 🗂️ Project Structure

The project is organized as follows:

### 📁 Main Files
- `app.py`
  The main Flask application file that handles routing, authentication, and all backend logic.

- `helpers.py`
  Contains helper functions such as login_required decorator, validation logic, and utility functions used across the app.

- `todolist.db`
  SQLite database that stores users and their tasks.

- `flask_session/`
  Stores session data for logged-in users.

---

### 📁 Templates (HTML Pages)
- `layout.html` → Base template used across all pages
- `index.html` → Home page showing all tasks
- `addtask.html` → Page to add new tasks
- `edit.html` → Edit existing tasks
- `detail.html` → View task details
- `login.html` → User login page
- `register.html` → User registration page
- `profile.html` → User profile page
- `about.html` → About the project page
- `apology.html` → Error handling page
- `pass.html` → Password-related page (reset/change functionality)

---

### 📁 Static Files
- `bootstrap5.css / bootstrap5.js` → Bootstrap framework for UI design
- `jquery.js` → JavaScript library for dynamic behavior
- `style.css` → Custom styling for the application
- `script.js` → Custom JavaScript logic
- `logo.png / main.png / user.jpg` → Images used in UI
- `favicon.ico` → Browser tab icon

---

## ⚙️ How the Project Works

When a user opens the application, they are directed to the login page if they are not authenticated. After logging in or registering, the user is taken to the main dashboard where all their tasks are displayed.

Users can add new tasks by providing a title, description, and deadline. Each task is stored in the SQLite database and linked to the logged-in user.

The user can also view task details, edit them, or delete them. The system calculates the remaining time for each task and visually highlights overdue tasks to help users prioritize their work.

---

## 🧠 Design Decisions

Flask was chosen because it provides a simple yet powerful framework for building web applications. SQLite was selected due to its simplicity and suitability for small-to-medium projects without requiring external database setup.

Bootstrap 5 was used to ensure the application is fully responsive and visually clean across different devices. JavaScript and jQuery were added to enhance interactivity and improve user experience.

The project was structured in a modular way to separate logic (app.py), helpers (helpers.py), templates, and static assets, making the code easier to maintain and extend.

---

## 🚀 Future Improvements

- Add email verification for registration
- Improve task filtering and sorting
- Add notifications for deadlines
- Add dark mode UI
- Improve mobile experience further

---

## 👤 Author

- Name: Waleed Hashem
- Year: 2026
- Country: Egypt
