from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    time.sleep(3)  # Wait to observe results
    driver.quit()

def test_search_add_to_cart(driver):
    """
    Test case to verify that a guest user can search for a product, add it to the cart,
    and verify the cart count on the nopCommerce Demo Store.
    """
    print("🚀 Starting test: Navigate to nopCommerce website")
    driver.get("https://demo.nopcommerce.com/")
    print("✅ Page loaded successfully")

    print("🔍 Searching for product: Apple MacBook Pro")
    search_bar = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "small-searchterms"))
    )
    search_bar.clear()
    search_bar.send_keys("Apple MacBook Pro")
    search_bar.send_keys(Keys.RETURN)
    print("✅ Search submitted")

    # Wait for search results to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-grid"))
    )

    print("🖱️ Clicking first product in search results")
    product_link = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-title a"))
    )
    product_link.click()
    print("✅ Product page opened")

    print("🛒 Handling product attributes if present")
    try:
        # Check for HDD attribute (common for desktops/laptops)
        hdd_option = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable((By.ID, "product_attribute_3_6"))
        )
        hdd_option.click()
        print("✅ HDD attribute selected")
    except:
        print("ℹ️ No HDD attribute found, proceeding without")

    print("➕ Clicking add to cart button")
    add_to_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".add-to-cart-button"))
    )
    add_to_cart_btn.click()
    print("✅ Add to cart clicked")

    print("⏳ Waiting for success notification")
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".bar-notification.success"))
    )
    print("✅ Success notification appeared")

    print("🔢 Checking cart count")
    cart_count = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "cart-qty"))
    ).text
    print(f"📊 Cart count: {cart_count}")

    assert cart_count != "(0)", f"Cart not updated, found {cart_count}"
    print("✅ Test Passed: Product added and cart count updated")
