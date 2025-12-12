# pages.py


from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
```
# pages.py


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)


class HomePage(BasePage):
    SEARCH_INPUT = (By.NAME, "search")        # adapt selector to target site
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def go_to(self, url):
        # pages.py
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        class BasePage:
            def __init__(self, driver, timeout=10):
                self.driver = driver
                self.wait = WebDriverWait(driver, timeout)

        class HomePage(BasePage):
            # adapt selector to target site
            SEARCH_INPUT = (By.NAME, "search")
            SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

            def go_to(self, url):
                self.driver.get(url)

            def search(self, term):
                self.wait.until(EC.visibility_of_element_located(
                    self.SEARCH_INPUT)).clear()
                self.driver.find_element(*self.SEARCH_INPUT).send_keys(term)
                self.driver.find_element(*self.SEARCH_BUTTON).click()

        class SearchResultsPage(BasePage):
            FIRST_RESULT_ADD = (
                By.CSS_SELECTOR, ".product-list .product:first-child .add-to-cart")
            FIRST_RESULT_NAME = (
                By.CSS_SELECTOR, ".product-list .product:first-child .product-name")
            CART_LINK = (By.CSS_SELECTOR, "a.cart")

            def add_first_result_to_cart(self):
                self.wait.until(EC.element_to_be_clickable(
                    self.FIRST_RESULT_ADD)).click()

            def get_first_result_name(self):
                return self.wait.until(EC.visibility_of_element_located(self.FIRST_RESULT_NAME)).text

            def go_to_cart(self):
                self.wait.until(EC.element_to_be_clickable(
                    self.CART_LINK)).click()

        class CartPage(BasePage):
            CART_ITEMS = (By.CSS_SELECTOR, ".cart-item .item-name")

            def get_cart_items(self):
                elems = self.wait.until(
                    EC.presence_of_all_elements_located(self.CART_ITEMS))
                return [e.text for e in elems]
