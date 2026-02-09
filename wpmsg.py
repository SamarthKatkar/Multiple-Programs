import pywhatkit as pwk
import pyautogui
import time

phone_number = ""   
message = "Hello, this is an automated message sent using Python."


pwk.sendwhatmsg_instantly(phone_number, message)


time.sleep(5)


pyautogui.press("enter")
