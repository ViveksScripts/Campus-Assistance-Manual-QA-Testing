import unittest
from suite import CampusPage


class Admin(CampusPage):
    def test_admin_blank(self):
        self.visit('/admin')
        self.click('Login')
        self.see('Invalid ID/Password')
        self.capture('TC-22-login')


if __name__ == '__main__':
    unittest.main(verbosity=2)
