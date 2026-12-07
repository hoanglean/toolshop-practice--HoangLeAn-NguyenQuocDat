import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.ui
def test_b4_a_add_to_cart_shows_a_toast(logged_in_page):
    """Goal: verify add-to-cart feedback.
    Precondition: the group's test user is signed in with a fresh cart.
    Expected: the success toast confirms the product was added."""
    product = HomePage(logged_in_page).open().open_product("Combination Pliers").add_to_cart()
    expect(product.toast.first).to_have_text("Product added to shopping cart.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_b_cart_has_a_total(logged_in_page):
    """Goal: verify the line price and cart total.
    Precondition: the group's test user starts with a fresh cart.
    Expected: both prices equal the product's unit price times two."""
    product = HomePage(logged_in_page).open().open_product("Combination Pliers")
    unit_price = product.price()
    cart = product.add_to_cart(quantity=2).go_to_cart()
    expect(cart.product_titles.first).to_have_text("Combination Pliers")
    expect(cart.quantities.first).to_have_value("2")
    assert cart.line_totals() == pytest.approx([unit_price * 2])
    assert cart.total_value() == pytest.approx(unit_price * 2)


@pytest.mark.regression
@pytest.mark.ui
def test_b4_c_search_without_results_counts_zero(page):
    """Goal: empty search state. Precondition: none. Expected: result counter says 0."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.search_result_count).to_contain_text("0")
    expect(home.no_results).to_have_text("There are no products found.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_d_login_empty_form_stays_on_login(page):
    """Goal: validation of the login form. Precondition: none. Expected: user stays on the login page."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(page).to_have_url(re.compile(r"/auth/login$"))
    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_e_header_has_contact_and_search(page):
    """Goal: header controls exist. Precondition: none. Expected: Contact link and Search button visible."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_f_home_lists_products(page, api):
    """Goal: the whole catalogue is browsable. Precondition: the API reports more than one page.
    Expected: the next-page control opens a page with other products."""
    meta = api.get("/products", params={"page": 1}).json()
    assert meta["total"] > meta["per_page"], "precondition: catalogue fits on one page"
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    first_page = home.product_names.all_inner_texts()
    home.go_to_next_page()
    expect(home.product_names.first).not_to_have_text(first_page[0])


@pytest.mark.regression
@pytest.mark.api
def test_b4_g_search_api_finds_wrench(api):
    """Goal: search endpoint answers. Precondition: none. Expected: results for 'wrench'."""
    names = [p["name"] for p in api.get("/products/search", params={"q": "wrench"}).json()["data"]]
    assert len(names) > 0
    assert all("wrench" in name.lower() for name in names), names
