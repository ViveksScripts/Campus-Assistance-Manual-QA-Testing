import unittest
from selenium.webdriver.support.ui import Select
from suite import CampusPage


class RequestForm(CampusPage):
    def test_validation(self):
        self.visit('/new-request')
        self.click('Submit request')
        for message in ['Please enter your full name.', 'Please select a service category.',
                        'Please describe your issue.']:
            self.see(message)
        self.capture('TC-15-required')

    def test_category_handoff(self):
        self.visit('/services/id-card')
        self.click('Raise a request for this service')
        category = Select(self.find('#category'))
        self.assertEqual(category.first_selected_option.text, 'ID Card')
        self.find('#name').send_keys('   ')
        self.find('#description').send_keys('   ')
        self.click('Submit request')
        self.see('Please enter your full name.')
        self.see('Please describe your issue.')
        self.assertNotIn('Please select a service category.', self.find('main').text)
        self.capture('TC-28-whitespace')


if __name__ == '__main__':
    unittest.main(verbosity=2)
