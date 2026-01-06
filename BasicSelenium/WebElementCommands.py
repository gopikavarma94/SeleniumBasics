import time

from selenium.webdriver.common.by import By

from BasicSelenium.Basic import Basic


class Command(Basic):
    def verifycommands(self):
        self.driver.get("https://selenium.qabible.in/simple-form-demo.php")
        textbox=self.driver.find_element(By.XPATH,"//input[@id='single-input-field']")
        textbox.send_keys("Gopika")
        messagebutton=self.driver.find_element(By.XPATH,"//button[@id='button-one']")
        messagebutton.click()
        messagetext=self.driver.find_element(By.XPATH,"//div[@id='message-one']")
        print(messagetext.text)
        print(messagetext.is_displayed())
        print(messagetext.is_enabled())
        textbox.clear()
        time.sleep(5)
comm=Command()
comm.initialize_Browser()
comm.verifycommands()