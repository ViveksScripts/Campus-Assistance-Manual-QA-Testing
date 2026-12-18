import unittest
from suite import CampusPage, BASE


class Assistant(CampusPage):
    def test_fallback(self):
        self.visit('/assistant')
        self.find('main input, main textarea').send_keys('ZZZQA404')
        self.click('Send')
        self.see('Create a support request')
        self.capture('TC-14-fallback')
        self.click('Create a support request')
        self.find('#description')
        self.assertTrue(self.driver.current_url.startswith(BASE + '/new-request'))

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
