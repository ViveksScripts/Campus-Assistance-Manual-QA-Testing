import unittest
from selenium.webdriver.common.keys import Keys
from suite import CampusPage


class Services(CampusPage):
    def test_catalogue(self):
        self.visit('/services')
        self.see('Academic Records')
        search = self.find('main input')
        search.send_keys('hOsTeL')
        self.see('Hostel')
        self.assertNotIn('Examination', self.find('main').text)
        self.capture('TC-06-hostel')
        search.clear()
        search.send_keys('ZZZ-QA-404')
        self.see('No services matched your search')
        self.capture('TC-08-empty')
        search.send_keys(Keys.CONTROL, 'a', Keys.NULL, Keys.BACKSPACE)
        self.see('Academic Records')
        self.see('Examination')


if __name__ == '__main__':
    unittest.main(verbosity=2)
