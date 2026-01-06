import time

import pyautogui
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from BasicSelenium.Basic import Basic


class HandleAction(Basic):
    def verifyrightclick(self):
        inputform=self.driver.find_element(By.XPATH,"//a[@class='nav-link' and @href='simple-form-demo.php']")
        actions=ActionChains(self.driver)
        actions.context_click(inputform).perform()
        time.sleep(5)
    def mousehover(self):
        inputform = self.driver.find_element(By.XPATH, "//a[@class='nav-link' and @href='simple-form-demo.php']")
        actions = ActionChains(self.driver)
        actions.move_to_element(inputform).perform()
        time.sleep(5)
    def drag(self):
        self.driver.get("https://selenium.qabible.in/drag-drop.php")
        dragable=self.driver.find_element(By.XPATH,"//span[text()='Draggable n°1']")
        droppable=self.driver.find_element(By.XPATH,"//div[@id='mydropzone']")
        actions = ActionChains(self.driver)
        actions.drag_and_drop(dragable,droppable).perform()  #drag and drops the element
        time.sleep(5)

    def verify_keyboard_action(self):
        # Simulate pressing Ctrl + T to open a new tab (using pyautogui)
        pyautogui.hotkey('ctrl', 't')
        time.sleep(2)  # Adding delay for visibility
        pyautogui.write('https://www.google.com')  # Typing URL
        pyautogui.press('enter')  # Pressing Enter
        time.sleep(5)
handle = HandleAction()
handle.initialize_Browser()
# handle.verifyrightclick()
#handle.mousehover()
#handle.drag()
handle.verify_keyboard_action()





















