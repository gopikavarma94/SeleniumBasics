import time

from selenium.webdriver.common.by import By

from BasicSelenium.Basic import Basic


class HandleAlert(Basic):
    def simplealert(self):
        self.driver.get("https://demoqa.com/alerts")
        alertbutton=self.driver.find_element(By.XPATH,"//button[@id='alertButton']")
        time.sleep(5)
        alertbutton.click()
        simplealert=self.driver.switch_to.alert
        print(simplealert.text)
        simplealert.accept()
    def confirmalert(self):
        self.driver.get("https://demoqa.com/alerts")
        confirmbutton=self.driver.find_element(By.XPATH,"//button[@id='confirmButton']")
        confirmbutton.click()
        confirmalert=self.driver.switch_to.alert
        #confirmalert.accept()
        confirmalert.dismiss()
        time.sleep(5)
    def promptalert(self):
        self.driver.get("https://demoqa.com/alerts")
        promtbutton=self.driver.find_element(By.XPATH,"//button[@id='promtButton']")
        promtbutton.click()
        promtalert=self.driver.switch_to.alert
        promtalert.send_keys("Gopika")
        promtalert.accept()
        time.sleep(5)


alert=HandleAlert()
alert.initialize_Browser()
#alert.simplealert()
#alert.confirmalert()
alert.promptalert()

