"""Shared browser fixture and entry point for all page tests."""
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

BASE = 'https://campusassistance.vercel.app'
OUT = Path(__file__).resolve().parents[1] / 'Evidence'


class CampusPage(unittest.TestCase):
    def setUp(self):
        OUT.mkdir(exist_ok=True)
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


if __name__ == '__main__':
    tests = unittest.defaultTestLoader.discover(str(Path(__file__).parent), 'test_*.py')
    if tests.countTestCases() == 0:
        raise SystemExit('No tests discovered')
    result = unittest.TextTestRunner(verbosity=2).run(tests)
    raise SystemExit(not result.wasSuccessful())
