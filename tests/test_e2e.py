# test_e2e.py
import os
import time
import pytest
from pages import HomePage, SearchResultsPage, CartPage

# set this env var for target site
BASE_URL = os.getenv("E2E_BASE_URL", "https://your-demo-site.example")
SEARCH_TERM = "laptop"   # change to relevant term for your site


def test_search_add_to_cart_and_verify(driver):
    homepage = HomePage(driver)
    results = SearchResultsPage(driver)
    cart = CartPage(driver)

    # 1) Go to homepage
    homepage.go_to(BASE_URL)

    # 2) Search for an item
    homepage.search(SEARCH_TERM)

    # 3) Capture the name of the first result
    first_name = results.get_first_result_name()
    assert first_name, "Expected a product name in search results"

    # 4) Add first result to cart
    results.add_first_result_to_cart()

    # optionally wait for cart modal / update
    time.sleep(1)  # replace with explicit wait for your site

    # test_e2e.py
    import os
    import time
    import pytest
    from pages import HomePage, SearchResultsPage, CartPage

    # set this env var for target site
    BASE_URL = os.getenv("E2E_BASE_URL", "https://your-demo-site.example")
    SEARCH_TERM = "laptop"   # change to relevant term for your site

    def test_search_add_to_cart_and_verify(driver):
        homepage = HomePage(driver)
        results = SearchResultsPage(driver)
        cart = CartPage(driver)

        # 1) Go to homepage
        homepage.go_to(BASE_URL)

        # 2) Search for an item
        homepage.search(SEARCH_TERM)

        # 3) Capture the name of the first result
        first_name = results.get_first_result_name()
        assert first_name, "Expected a product name in search results"

        # 4) Add first result to cart
        results.add_first_result_to_cart()

        # optionally wait for cart modal / update
        time.sleep(1)  # replace with explicit wait for your site

        # 5) Go to cart
        results.go_to_cart()

        # 6) Verify the item is in cart
        items = cart.get_cart_items()
        assert any(
            first_name in name for name in items), f"Expected '{first_name}' in cart items: {items}"
