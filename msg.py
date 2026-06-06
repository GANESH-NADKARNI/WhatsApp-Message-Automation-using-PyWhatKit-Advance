import pywhatkit as pwk
import time

# Replace with the recipient's phone number (include country code)
phone_number = "+911234567890"

# Replace with your message
message = "Hello! This is a test message sent using pywhatkit."

for i in range(4):
    pwk.sendwhatmsg_instantly(phone_number,f"{i+1}.{message}" , tab_close=True, close_time=5)
    time.sleep(3)  # Add a longer delay to ensure proper execution



