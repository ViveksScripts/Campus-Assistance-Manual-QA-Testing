import re
import unittest
from selenium.webdriver.support.ui import Select
from suite import CampusPage


class Tracking(CampusPage):
    def test_ticket(self):
        self.visit('/new-request')
        self.find('#name').send_keys('Demo Student')
        Select(self.find('#category')).select_by_visible_text('Admission')
        issue = 'Please confirm which documents are required for admission.'
        self.find('#description').send_keys(issue)
        self.click('Submit request')
        self.see('Request submitted')
        ticket = re.search(r'CSJMU-[0-9]+', self.find('main').text).group()
        self.capture('TC-17-created')
        self.click('Track this ticket')
        self.see('All your requests')
        self.driver.refresh()
        self.see(ticket)
        field = self.find('main input')
        field.send_keys('CSJMU-9999')
        self.click('Track')
        self.see('No ticket found')
        field.clear()
        field.send_keys(ticket.lower())
        self.click('Track')
        self.see(issue)
        self.assertNotIn('No ticket found', self.find('main').text)
        self.capture('TC-21-tracked')


if __name__ == '__main__':
    unittest.main(verbosity=2)
