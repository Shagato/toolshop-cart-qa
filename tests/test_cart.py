import os

from playwright.sync_api import Page, expect

BASE_URL = os.getenv("TOOLSHOP_BASE_URL", "https://practicesoftwaretesting.com")
PLIERS_ID = os.getenv("TOOLSHOP_PLIERS_ID", "01MA289D5TE6XE1H181Q2ZMY68")
HAMMER_ID = os.getenv("TOOLSHOP_HAMMER_ID", "01MA289D6A6NR2DEE66SN51FHT")


def open_cart_with_pliers_and_hammer(page: Page):
    for product_id in (PLIERS_ID, HAMMER_ID):
        page.goto(f"{BASE_URL}/product/{product_id}")
        page.locator('[data-test="add-to-cart"]').click()
        expect(page.get_by_role("alert").filter(has_text="added")).to_be_visible()

    page.locator('[data-test="nav-cart"]').click()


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
