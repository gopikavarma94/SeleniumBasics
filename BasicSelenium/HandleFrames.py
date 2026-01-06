from selenium.webdriver.common.by import By

from BasicSelenium.Basic import Basic


class HandleFrames(Basic):
    def verifyframes(self):
        self.driver.get("https://demoqa.com/frames")
        totalframes=self.driver.find_elements(By.TAG_NAME,"iframe")
        print(totalframes)
        print(len(totalframes))
        findelement=self.driver.find_element(By.XPATH,"//iframe[ @ id = 'frame1']")
        self.driver.switch_to.frame(findelement)
        sample_element=self.driver.find_element(By.XPATH,"//h1[@id='sampleHeading']")
        print(sample_element.text)
        self.driver.switch_to.default_content()
frame=HandleFrames()
frame.initialize_Browser()
frame.verifyframes()