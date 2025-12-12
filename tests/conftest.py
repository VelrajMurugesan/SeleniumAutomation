# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="session")
def chrome_options():
    opts = Options()
    opts.add_argument("--start-maximized")
    # opts.add_argument("--headless=new")  # uncomment for headless runs
    return opts


@pytest.fixture(scope="function")
def driver(chrome_options, request):
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # make driver available to tests
    yield driver

    # on teardown, take screenshot if test failed
    if request.node.rep_call.failed:
        test_name = request.node.name
        driver.save_screenshot(f"screenshots/{test_name}.png")
    driver.quit()

# hook to get test outcome so we can use it in fixture


def pytest_runtest_makereport(item, call):
    # attach the report object to item so fixtures can see if it failed
    if "driver" in item.fixturenames:
        if call.when == "call":
            item.rep_call = item._store.get(item, None)  # fallback
    # normal behavior (still return the report)
    # But to ensure rep_call exists:
    outcome = item.config.hook.pytest_report_teststatus(report=call)
