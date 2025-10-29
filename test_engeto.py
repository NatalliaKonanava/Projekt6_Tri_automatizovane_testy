import re
from playwright.sync_api import Page, expect

BASE_URL = "https://engeto.cz/"

def close_cookie_banner_if_visible(page: Page):
    """Zavře cookie banner, pokud je viditelný"""
    cookie_button = page.locator("button:has-text('Souhlasím')")
    if cookie_button.is_visible():
        cookie_button.click(force=True)
        page.wait_for_timeout(500)  # krátká pauza, aby banner zmizel


def test_homepage_title(page: Page):
    """Test 1: Kontrola, zda název stránky obsahuje 'Engeto'."""
    page.goto(BASE_URL)
    expect(page).to_have_title(re.compile("ENGETO", re.IGNORECASE))

def test_navigation_courses_visible(page: Page):
    """Test 2: Kontrola, zda stránka obsahuje položku nabídky 'Kurzy'."""
    page.goto(BASE_URL)
    if page.locator("button:has-text('Souhlasím')").is_visible():
        page.locator("button:has-text('Souhlasím')").click()
    courses_link = page.get_by_role("link", name="Kurzy", exact=True)
    expect(courses_link).to_be_visible()



def test_footer_contact_visible(page: Page):
    """Test 3: Kontrola, že v patičce je kontakt a odkaz na email funguje"""
    page.goto(BASE_URL)
    close_cookie_banner_if_visible(page)

    # Najdeme odkaz na email v patičce
    email_link = page.locator("footer a[href^='mailto:']")
    expect(email_link).to_be_visible()

    # Ověříme, že href obsahuje validní email
    href_value = email_link.get_attribute("href")
    assert href_value is not None and "@" in href_value, f"Email link invalid: {href_value}"