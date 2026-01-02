# 💰 Personal Expense Tracker

A simple, habit-forming personal expense tracker built with Python and Streamlit. This application helps you log daily expenses, manage custom categories, and visualize spending habits through interactive analytics.

## 🚀 Key Features

*   **Daily Reminder System**: Sends a daily notification asking "Have you entered today’s transaction?" (Notification mechanism varies based on OS).
*   **Easy Entry**: Fast and clean interface to log expenses with amount, category, and notes.
*   **Analytics Dashboard**: Visual breakdown of expenses using interactive pie charts (excludes zero-spending categories).
*   **Category Management**: Add custom categories to fit your lifestyle.
*   **Local Data Privacy**: All data is stored locally in a SQLite database.

## 🛠️ Tech Stack

*   **Language**: Python 3.8+
*   **UI Framework**: Streamlit
*   **Data Manipulation**: Pandas
*   **Database**: SQLite3
*   **Visualization**: Plotly Express
*   **Scheduling**: `schedule` library

## 📂 Project Structure

```
expense-tracker/
│
├── app.py                # Main Streamlit application
├── database/
│   └── db.py             # Database connection & CRUD operations
├── reminders/
│   └── notifier.py       # Daily reminder logic & scheduler
├── analytics/
│   └── charts.py         # Visualization logic
├── categories/
│   └── manager.py        # Category management
├── requirements.txt      # Project dependencies
└── README.md             # Documentation
```

## ⚙️ Setup & Installation

1.  **Clone the repository** (or navigate to the directory):
    ```bash
    cd expense-tracker
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏃‍♂️ How to Run

### 1. Launch the App
To start the expense tracker interface:
```bash
streamlit run app.py
```
The app will open in your default browser at `http://localhost:8501`.

### 2. Enable Daily Reminders
To start the background reminder service (sends notifications at 8:00 PM):
```bash
python3 reminders/notifier.py
```
*Note: Keep this terminal window open or run it in the background/as a cron job to ensure notifications trigger.*

## 🔔 Notes on Notifications
This project uses OS-native notifications:
*   **macOS**: Uses AppleScript (`osascript`) for native banners.
*   **Windows**: Uses `plyer`.
*   **Linux/Other**: Prints to terminal.

## 📊 Analytics Logic
The pie chart visualization is designed to be clutter-free:
- Aggregates spending by **Category**.
- **Excluded**: Categories with $0 spending are automatically filtered out from the visualization.

---
*Built as a portfolio project demonstrating proper software architecture, modularity, and clean UI design.* 
