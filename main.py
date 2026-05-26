import time
from playwright.sync_api import Playwright, sync_playwright


def run(playwright: Playwright) -> None:

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    print("Acessando o meu GitHub...")
    page.goto("https://github.com/?locale=pt-br")


    page.get_by_role("button", name="Search or jump to…").click()
    page.get_by_role("combobox", name="Search").fill("felipe canazza")
    page.get_by_role("combobox", name="Search").press("Enter")


    page.get_by_test_id("nav-item-users").click()
    page.get_by_test_id("github-avatar").click()
    page.get_by_role("link", name="Canazza", exact=True).click()

    print("Perfil encontrado com sucesso!")


    time.sleep(60)
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)