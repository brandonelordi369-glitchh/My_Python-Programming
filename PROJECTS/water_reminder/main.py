#!/usr/bin/env python3

import time
import notify2

notify2.init("My Water App")

while True:
    notification = notify2.Notification(
        "Sip some water!", 
        "It's done bro.. Drink some water."
    )

    notification.show()
    time.sleep(3)  # 3600
