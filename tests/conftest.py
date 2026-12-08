import os
import pytest
import requests
from playwright.sync_api import sync_playwright

BASE_UI_URL = os.getenv("PETCLINIC_UI_URL", "http://localhost:8080")


@pytest.fixture(scope="session")
def ui_base_url():
    return BASE_UI_URL.rstrip("/")


@pytest.fixture
def page(ui_base_url):
    # Usa esperas automáticas do Playwright (sem time.sleep fixo)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(base_url=ui_base_url)
        page = context.new_page()
        page.set_default_timeout(10000)
        yield page
        context.close()
        browser.close()


@pytest.fixture
def http_session():
    session = requests.Session()
    session.headers.update({"Accept": "text/html,application/xhtml+xml,*/*"})
    yield session
    session.close()