from selenium.webdriver.common.by import By

from BasicSelenium.Basic import Basic


class Tables(Basic):
    def verifytable(self):
        self.driver.get("https://selenium.qabible.in/table-pagination.php")
        basic=self.driver.find_element(By.XPATH,"// table[ @ id = 'dtBasicExample']")
        print(basic.text)
        print(self.driver.find_element(By.XPATH,"//table[@id='dtBasicExample']/tbody/tr[3]").text)
        print(self.driver.find_element(By.XPATH,"//table[@id='dtBasicExample']/tbody/tr[3]/td[2]").text)
table=Tables()
table.initialize_Browser()
table.verifytable()
