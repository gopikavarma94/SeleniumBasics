from BasicSelenium.Basic import Basic


class NavigationCommands(Basic):
    def verifynavigation(self):
        self.driver.get("https://www.amazon.in/")
        #Navigation Commands
        self.driver.back()
        self.driver.forward()
        self.driver.refresh()
navigation=NavigationCommands()
navigation.initialize_Browser()
navigation.verifynavigation()
