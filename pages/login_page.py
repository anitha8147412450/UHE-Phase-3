
class LoginPage:
    def __init__(self, page):
        self.page = page
    def navigate(self):
        self.page.goto("https://uheph3qa.demo.aezion.com/")

    def login(self, username, password):
        self.page.get_by_placeholder("Email").fill(username)
        self.page.get_by_placeholder("Password").fill(password)

        self.page.click("button[type='submit']")
