import pyautogui

pyautogui.press('win')
pyautogui.write('Google Chrome')
pyautogui.press('enter')

pyautogui.moveTo(2000,5,duration=1)
pyautogui.click()