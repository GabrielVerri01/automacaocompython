import pyautogui
import time 

time.sleep(5)
# print(pyautogui.position())
pyautogui.click(x=417, y=750)
time.sleep(3)
pyautogui.click(x=433, y=416)
time.sleep(3)
pyautogui.write("chat gpt")
pyautogui.press("enter")
time.sleep(3)
pyautogui.click(x=321, y=516)
time.sleep(3)
pyautogui.click(x=512, y=282)
pyautogui.write("qual o preço do dolar hoje?")
pyautogui.press("enter")
