# 📋 To-Do List

A command-line to-do list application built in Python that allows users to track tasks, mark them as completed, and review their progress over time.

---

## 🚀 Features

- ➕ Add new tasks  
- 🕒 View unfinished tasks  
- ✅ View completed tasks  
- ✔️ Mark tasks as completed  
- ↩️ Mark completed tasks as unfinished  
- 💾 Automatically saves tasks to a file  
- 🔄 Loads tasks when the program starts  
- 📊 Displays a summary of progress (unfinished vs completed)  
- 🎨 Clean and user-friendly terminal interface  

---

## 🛠️ Technologies Used

- Python 3  
- File handling (`open`, read/write)  
- Built-in data structures (lists & dictionaries)  

---

## ▶️ How to Run

1. Make sure Python is installed  
2. Download or clone this repository  
3. Open `todo_list.py` in Thonny or any Python editor  
4. Run the program  

---

## 💡 How It Works

- Tasks are stored as dictionaries with:
  - a name  
  - a completion status (True/False)  

- All tasks are saved in a file called `tasks.txt`  

- When the program starts:
  - it loads existing tasks from the file  
  - displays a summary of progress  

---

## 📁 Project Structure

 - todo_list.py
 - tasks.txt
 - README.md

---

## 📊 Example Output

```
📋  YOUR TO-DO LIST
===================================
🕒 Unfinished: 2 | ✅ Completed: 1
-----------------------------------

1️⃣  Add task
2️⃣  View unfinished tasks
3️⃣  View completed tasks
4️⃣  Mark task as completed
5️⃣  Mark task as unfinished
6️⃣  Quit
```

## 🔮 Future Improvements

- 🗑️ Delete tasks  
- ⭐ Add priority levels  
- 📅 Add due dates  
- 🌈 Add colour styling to terminal  
- 🖥️ Build a GUI version  

---

## 👤 Author

Created by Stephnakass

---
