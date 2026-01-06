from BasicSelenium.Basic import Basic


class BrowserCommand(Basic):
    def verifyCommands(self):
        #BrowserCommands
        print(self.driver.title)
        print(self.driver.current_url)
        print(self.driver.current_window_handle)
        print(self.driver.window_handles)
        print(self.driver.page_source)
command=BrowserCommand()
command.initialize_Browser()
command.verifyCommands()

