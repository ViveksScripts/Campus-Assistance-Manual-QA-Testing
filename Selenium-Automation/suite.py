"""Run from the repository root with Python 3.12 and Selenium 4."""
import re
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait

BASE = 'https://campusassistance.vercel.app'
OUT = Path('Evidence')
OUT.mkdir(exist_ok=True)


class CampusTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--headless=new')
        options.add_argument('--window-size=1440,1250')
        self.driver = webdriver.Chrome(options=options)
        self.addCleanup(self.driver.quit)
        self.wait = WebDriverWait(self.driver, 12)

    def find(self, selector):
        return self.wait.until(lambda d: d.find_element(By.CSS_SELECTOR, selector))

    def visit(self, path):
        self.driver.get(BASE + path)
        self.find('main')

    def see(self, phrase):
        self.wait.until(lambda d: phrase in d.find_element(By.TAG_NAME, 'main').text,
                        message=f'Missing text: {phrase}')

    def click(self, label):
        self.wait.until(lambda d: d.find_element(
            By.XPATH, f'//main//*[self::button or self::a][normalize-space(.)="{label}"]')).click()

    def capture(self, name):
        self.assertTrue(self.driver.save_screenshot(str(OUT / (name + '.png'))))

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

    def test_validation(self):
        self.visit('/new-request')
        self.click('Submit request')
        for message in ['Please enter your full name.', 'Please select a service category.',
                        'Please describe your issue.']:
            self.see(message)
        self.capture('TC-15-required')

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

    def test_admin_blank(self):
        self.visit('/admin')
        self.click('Login')
        self.see('Invalid ID/Password')
        self.capture('TC-22-login')

    def test_lost_card(self):
        self.visit('/assistant')
        question = 'I lost my ID card. How do I get a duplicate?'
        self.find('main input, main textarea').send_keys(question)
        self.click('Send')
        self.see('View ID Card details')
        answer = self.find('main').text.lower()
        self.capture('TC-25-assistant')
        self.click('View ID Card details')
        self.see('FIR / written complaint copy for a lost card')
        self.capture('TC-26-documents')
        self.assertRegex(answer, r'\bfir\b|complaint', 'BUG-01: missing lost-card document in chat')


if __name__ == '__main__':
    unittest.main(verbosity=2)

