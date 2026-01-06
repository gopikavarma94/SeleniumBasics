import time

from selenium import webdriver


class Basic:
    def __init__(self):
        self.driver=None
    def initialize_Browser(self):
        #self.driver=webdriver.Chrome()  #webdriver is a class in selenium plugin
        self.driver=webdriver.Edge()
        self.driver.get("https://selenium.qabible.in/")
        self.driver.maximize_window()
        time.sleep(5)
    def closebrowser(self):
        #self.driver.quit() # to close whole window
        self.driver.close() # to close the tab
"""basic=Basic()
basic.initialize_Browser()
basic.closebrowser()"""
