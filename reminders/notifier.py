import schedule
import time
import os
import platform
import sys

def send_notification():
    title = "Daily Expense Reminder"
    message = "Have you entered today’s transaction?"
    
    system = platform.system()
    
    if system == "Darwin":  # macOS
        # Using osascript for macOS notifications
        os.system(f"""osascript -e 'display notification "{message}" with title "{title}"'""")
        # Also print to terminal
        print(f"[{time.strftime('%H:%M:%S')}] {title}: {message}")
        
    elif system == "Windows":
        from plyer import notification
        notification.notify(
            title=title,
            message=message,
            timeout=10
        )
    else:
        # Linux / other
        print(f"\n🔔 {title}: {message}")

def start_scheduler():
    print("Expense Tracker Reminder Service Started...")
    print("You will be reminded daily at 20:00 (8 PM).")
    
    # Schedule the job
    schedule.every().day.at("20:00").do(send_notification)
    
    # Also run once immediately for testing if argument --test is passed
    if "--test" in sys.argv:
        send_notification()
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nReminder service stopped.")

if __name__ == "__main__":
    start_scheduler()
