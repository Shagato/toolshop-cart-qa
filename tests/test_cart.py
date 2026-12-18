import os
from urllib.parse import urlsplit

from playwright.sync_api import Page, expect

BASE_URL = os.getenv("TOOLSHOP_BASE_URL", "https://practicesoftwaretesting.com")
API_URL = os.getenv("TOOLSHOP_API_URL", "https://api.practicesoftwaretesting.com")
PLIERS = "Slip Joint Pliers"
HAMMER = "Thor Hammer"


def add_product(page: Page, product_name: str, quantity: int = 1):
    response = page.request.get(f"{API_URL}/products/search", params={"q": product_name})
    expect(response).to_be_ok()
    matches = [
        product for product in response.json()["data"] if product["name"] == product_name
    ]
    assert len(matches) == 1, f"Expected one catalog match for {product_name}"
    page.goto(f"{BASE_URL}/product/{matches[0]['id']}")
    if quantity != 1:
        page.locator('[data-test="quantity"]').fill(str(quantity))
    page.locator('[data-test="add-to-cart"]').click()
    expect(page.get_by_role("alert").filter(has_text="added")).to_be_visible()


def open_cart(page: Page):
    page.locator('[data-test="nav-cart"]').click()


def open_cart_with_pliers_and_hammer(page: Page):
    add_product(page, PLIERS)
    add_product(page, HAMMER)
    open_cart(page)


def cart_row(page: Page, product: str):
    return page.get_by_role("row").filter(has=page.get_by_text(product, exact=True))


def quantity_field(page: Page, product: str = "Slip Joint Pliers"):
    return page.get_by_label(f"Quantity for {product}", exact=True)


def expect_total(page: Page, total: str):
    expect(page.locator('[data-test="cart-total"]')).to_have_text(total)


def change_quantity(page: Page, quantity: str):
    field = quantity_field(page)
    field.fill(quantity)
    field.press("Tab")


def test_cart_01_add_single_item(page: Page):
    add_product(page, PLIERS)
    open_cart(page)
    expect(cart_row(page, "Slip Joint Pliers")).to_have_count(1)
    expect(quantity_field(page)).to_have_value("1")
    expect_total(page, "$9.17")


def test_cart_02_add_distinct_items(page: Page):
    open_cart_with_pliers_and_hammer(page)
    expect(quantity_field(page)).to_have_value("1")
    expect(quantity_field(page, "Thor Hammer")).to_have_value("1")
    expect_total(page, "$20.31")


def test_cart_03_add_same_item_twice(page: Page):
    add_product(page, PLIERS)
    add_product(page, PLIERS)
    open_cart(page)
    expect(cart_row(page, "Slip Joint Pliers")).to_have_count(1)
    expect(quantity_field(page)).to_have_value("2")
    expect_total(page, "$18.34")


def test_cart_04_increasing_pliers_quantity_updates_total(page: Page):
    open_cart_with_pliers_and_hammer(page)
    pliers_qty = page.get_by_label("Quantity for Slip Joint Pliers", exact=True)
    hammer_qty = page.get_by_label("Quantity for Thor Hammer", exact=True)
    pliers_row = page.get_by_role("row").filter(
        has=page.get_by_text("Slip Joint Pliers", exact=True)
    )
    pliers_line_total = pliers_row.locator('[data-test="line-price"]')
    cart_total = page.locator('[data-test="cart-total"]')

    expect(pliers_qty).to_have_value("1")
    expect(hammer_qty).to_have_value("1")
    expect(cart_total).to_have_text("$20.31")

    pliers_qty.fill("2")
    pliers_qty.press("Tab")

    expect(pliers_line_total).to_have_text("$18.34")
    expect(cart_total).to_have_text("$29.48")
    expect(pliers_qty).to_have_value("2")
    expect(hammer_qty).to_have_value("1")


def test_cart_05_decrease_quantity(page: Page):
    open_cart_with_pliers_and_hammer(page)
    change_quantity(page, "2")
    expect_total(page, "$29.48")
    change_quantity(page, "1")
    expect_total(page, "$20.31")
    expect(quantity_field(page)).to_have_value("1")
    expect(quantity_field(page, "Thor Hammer")).to_have_value("1")


def test_cart_06_fractional_quantity_is_not_retained(page: Page):
    add_product(page, PLIERS)
    open_cart(page)
    change_quantity(page, "1.5")
    expect(quantity_field(page)).not_to_have_value("1.5")
    expect_total(page, "$9.17")


def test_cart_07_negative_quantity_is_not_retained(page: Page):
    add_product(page, PLIERS)
    open_cart(page)
    change_quantity(page, "-1")
    expect(quantity_field(page)).not_to_have_value("-1")
    expect_total(page, "$9.17")


def test_cart_08_removing_hammer_preserves_pliers_quantity(page: Page):
    open_cart_with_pliers_and_hammer(page)
    pliers_qty = page.get_by_label("Quantity for Slip Joint Pliers", exact=True)
    hammer_row = page.get_by_role("row").filter(
        has=page.get_by_text("Thor Hammer", exact=True)
    )
    cart_total = page.locator('[data-test="cart-total"]')

    expect(hammer_row.get_by_label("Quantity for Thor Hammer")).to_have_value("1")
    pliers_qty.fill("2")
    pliers_qty.press("Tab")
    expect(cart_total).to_have_text("$29.48")

    hammer_row.locator("a.btn-danger").click()

    expect(hammer_row).to_have_count(0)
    expect(pliers_qty).to_have_value("2")
    expect(cart_total).to_have_text("$18.34")


def test_cart_09_remove_only_line(page: Page):
    add_product(page, PLIERS)
    open_cart(page)
    cart_row(page, "Slip Joint Pliers").locator("a.btn-danger").click()
    expect(cart_row(page, "Slip Joint Pliers")).to_have_count(0)
    expect(page.get_by_text("The cart is empty. Nothing to display.")).to_be_visible()
    expect(page.locator('[data-test="cart-total"]')).to_have_count(0)


def test_cart_10_refresh_preserves_cart(page: Page):
    open_cart_with_pliers_and_hammer(page)
    expect_total(page, "$20.31")
    page.reload()
    expect(quantity_field(page)).to_have_value("1")
    expect(quantity_field(page, "Thor Hammer")).to_have_value("1")
    expect_total(page, "$20.31")


def test_cart_11_subtotal_adds_non_whole_prices(page: Page):
    open_cart_with_pliers_and_hammer(page)
    pliers = cart_row(page, "Slip Joint Pliers")
    hammer = cart_row(page, "Thor Hammer")
    expect(pliers.locator('[data-test="line-price"]')).to_have_text("$9.17")
    expect(hammer.locator('[data-test="line-price"]')).to_have_text("$11.14")
    expect_total(page, "$20.31")


def test_cart_12_add_three_from_product_page(page: Page):
    add_product(page, PLIERS, quantity=3)
    open_cart(page)
    expect(quantity_field(page)).to_have_value("3")
    expect_total(page, "$27.51")



def open_single_pliers_cart(page: Page):
    add_product(page, PLIERS)
    carts_url = f"{API_URL}/carts/"

    def is_cart_read(response):
        parsed = urlsplit(response.url)
        url_without_query = parsed._replace(query="", fragment="").geturl()
        return (
            response.request.method == "GET"
            and url_without_query.startswith(carts_url)
            and "/" not in url_without_query.removeprefix(carts_url)
            and bool(url_without_query.removeprefix(carts_url))
        )

    with page.expect_response(is_cart_read) as cart_read:
        open_cart(page)

    expect(quantity_field(page)).to_have_value("1")
    expect_total(page, "$9.17")
    response = cart_read.value
    assert response.ok, f"Initial cart read returned HTTP {response.status}"
    return response.url


def change_quantity_with_response(page: Page, cart_url: str, quantity: str):
    with page.expect_response(
        lambda response: (
            response.request.method == "PUT"
            and response.url == f"{cart_url}/product/quantity"
        )
    ) as update:
        change_quantity(page, quantity)
    return update.value


def test_cart_13_rejected_fraction_keeps_saved_quantity(page: Page):
    cart_url = open_single_pliers_cart(page)
    response = change_quantity_with_response(page, cart_url, "1.5")
    assert response.status == 422
    assert "quantity" in response.json()["errors"]

    saved = page.request.get(cart_url)
    expect(saved).to_be_ok()
    assert [
        (item["product"]["name"], item["quantity"]) for item in saved.json()["cart_items"]
    ] == [(PLIERS, 1)]


def test_cart_14_refresh_restores_last_accepted_quantity(page: Page):
    cart_url = open_single_pliers_cart(page)
    response = change_quantity_with_response(page, cart_url, "1.5")
    assert response.status == 422

    page.reload()

    expect(quantity_field(page)).to_have_value("1")
    expect_total(page, "$9.17")


def test_cart_15_whole_quantity_recovers_after_rejected_fraction(page: Page):
    cart_url = open_single_pliers_cart(page)
    rejected = change_quantity_with_response(page, cart_url, "1.5")
    assert rejected.status == 422

    accepted = change_quantity_with_response(page, cart_url, "2")
    assert accepted.ok, f"Valid quantity update returned HTTP {accepted.status}"
    expect(quantity_field(page)).to_have_value("2")
    expect_total(page, "$18.34")

    saved = page.request.get(cart_url)
    expect(saved).to_be_ok()
    assert [
        (item["product"]["name"], item["quantity"]) for item in saved.json()["cart_items"]
    ] == [(PLIERS, 2)]
