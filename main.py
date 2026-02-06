import time
from plyer import notification

while True:
    print("Please! Sip some water now! 💧")
    notification.notify(title="Please drink water", message="Its important to stay hydrated!")
    time.sleep(60*60)  # Remind every hour



'''
# ============================================================================
# WATER REMINDER NOTIFICATION PROGRAM
# ============================================================================
# This program sends periodic desktop notifications to remind you to drink water
# Uses the 'plyer' library for cross-platform desktop notifications
# ============================================================================

import time         # Import time module for delays and sleep functionality
from plyer import notification  # Import notification module from plyer library
                                 # plyer works on Windows, macOS, and Linux

# ============================================================================
# MAIN LOOP: CONTINUOUS WATER REMINDERS
# ============================================================================
# Infinite loop that runs forever until manually stopped (Ctrl+C)
while True:
    
    # ------------------------------------------------------------------------
    # Display reminder message in the console/terminal
    # ------------------------------------------------------------------------
    # Print a friendly reminder message with water droplet emoji
    # This appears in your terminal/command prompt window
    print("Please! Sip some water now! 💧")
    
    # ------------------------------------------------------------------------
    # Send desktop notification
    # ------------------------------------------------------------------------
    # notification.notify() displays a system notification popup
    # This appears in your system's notification area (taskbar/notification center)
    #
    # Parameters:
    # - title: The heading/title of the notification (bold text at top)
    # - message: The main body text of the notification (description)
    #
    # On Windows: Appears as a toast notification in bottom-right corner
    # On macOS: Appears in the notification center
    # On Linux: Depends on desktop environment (GNOME, KDE, etc.)
    notification.notify(
        title="Please drink water",              # Notification heading
        message="Its important to stay hydrated!" # Notification body text
    )
    
    # ------------------------------------------------------------------------
    # Wait before next reminder
    # ------------------------------------------------------------------------
    # time.sleep() pauses the program for specified number of SECONDS
    # 
    # Calculation breakdown:
    # - 60 seconds = 1 minute
    # - 60 minutes = 1 hour
    # - 60 * 60 = 3600 seconds = 1 hour
    #
    # This creates a 1-hour delay between each reminder
    # After sleeping, the loop repeats and sends another notification
    time.sleep(60 * 60)  # Sleep for 3600 seconds (1 hour)
    
    # After sleep ends, loop continues → print message → send notification → sleep again

# ============================================================================
# TO STOP THE PROGRAM:
# ============================================================================
# Since this is an infinite loop (while True), it runs forever
# To stop it manually:
# - Press Ctrl+C in the terminal/command prompt
# - Or close the terminal window
# ============================================================================
```

---

## **How It Works:**

### **Timeline Example:**
```
# 12:00 PM → Notification sent → "Please drink water"
#            ↓
#            Wait 1 hour (3600 seconds)
#            ↓
# 1:00 PM  → Notification sent → "Please drink water"
#            ↓
#            Wait 1 hour
#            ↓
# 2:00 PM  → Notification sent → "Please drink water"
#            ↓
#            (continues forever...)
'''