# QA Internship Assignment (nopCommerce Demo Store)

This document outlines the QA internship assignment for testing the nopCommerce Demo Store[](https://demo.nopcommerce.com/). The assignment covers test case design, bug reporting, test data design, exploratory testing, and an automation script for the shopping cart and related functionalities.

## Part 1: Test Case Design for Shopping Cart Module
### Test Case 1
- **Test Case ID**: TC_CART_01
- **Description**: Add single item to cart
- **Preconditions**: User is on the nopCommerce homepage, logged in or proceeding as a guest.
- **Test Steps**:
  1. Navigate to the homepage.
  2. Click on a product (e.g., "Apple MacBook Pro 13-inch").
  3. Click "Add to cart" on the product page.
  4. Go to the Shopping Cart page via the cart link.
- **Expected Result**: Product is displayed in the cart with correct name, price, and quantity (1).

### Test Case 2
- **Test Case ID**: TC_CART_02
- **Description**: Add multiple different items
- **Preconditions**: User is on the homepage, logged in or proceeding as a guest.
- **Test Steps**:
  1. Add "Apple MacBook Pro 13-inch" to the cart.
  2. Add "HTC One M8 Android L 5.0 Lollipop" to the cart.
  3. Open the Shopping Cart page.
- **Expected Result**: Both products appear in the cart with correct details (name, price, quantity) and subtotal.

### Test Case 3
- **Test Case ID**: TC_CART_03
- **Description**: Add same item twice
- **Preconditions**: User is on the homepage, logged in or proceeding as a guest.
- **Test Steps**:
  1. Navigate to the product page for "Nikon D5500 DSLR".
  2. Click "Add to cart" twice.
  3. Go to the Shopping Cart page.
- **Expected Result**: Cart shows "Nikon D5500 DSLR" with quantity updated to 2, not duplicate entries.

### Test Case 4
- **Test Case ID**: TC_CART_04
- **Description**: Update item quantity
- **Preconditions**: At least one product is in the cart.
- **Test Steps**:
  1. Open the Shopping Cart page.
  2. Change the quantity of "Apple MacBook Pro 13-inch" from 1 to 3.
  3. Click "Update shopping cart".
- **Expected Result**: Cart shows updated quantity (3) and recalculated total.

### Test Case 5
- **Test Case ID**: TC_CART_05
- **Description**: Remove single item
- **Preconditions**: At least one product is in the cart.
- **Test Steps**:
  1. Open the Shopping Cart page.
  2. Check the box next to "Apple MacBook Pro 13-inch".
  3. Click "Update shopping cart" to remove the product.
- **Expected Result**: Product is removed, and the cart updates the subtotal.

### Test Case 6
- **Test Case ID**: TC_CART_06
- **Description**: Remove all items
- **Preconditions**: At least two products are in the cart.
- **Test Steps**:
  1. Open the Shopping Cart page.
  2. Check the boxes next to all products (e.g., "Apple MacBook Pro 13-inch" and "HTC One M8").
  3. Click "Update shopping cart" to remove all items.
- **Expected Result**: Cart becomes empty and shows "Your shopping cart is empty!"

### Test Case 7
- **Test Case ID**: TC_CART_07
- **Description**: Cart summary check
- **Preconditions**: At least two products are in the cart.
- **Test Steps**:
  1. Add "Apple MacBook Pro 13-inch" ($1,800.00) and "HTC One M8" ($24.99) to the cart.
  2. Open the Shopping Cart page.
  3. Verify the subtotal.
- **Expected Result**: Subtotal equals the sum of individual prices multiplied by quantities ($1,824.99).

### Test Case 8
- **Test Case ID**: TC_CART_08
- **Description**: Cart persistence after navigation
- **Preconditions**: At least one product is in the cart.
- **Test Steps**:
  1. Add a product (e.g., "Nikon D5500 DSLR") to the cart.
  2. Navigate back to the homepage.
  3. Open the Shopping Cart page again.
- **Expected Result**: Cart still shows the added product with correct details.

### Test Case 9
- **Test Case ID**: TC_CART_09
- **Description**: Cart persistence after logout/login
- **Preconditions**: User is logged in with at least one product in the cart.
- **Test Steps**:
  1. Add a product (e.g., "Apple MacBook Pro 13-inch") to the cart.
  2. Log out.
  3. Log in again with the same credentials.
  4. Open the Shopping Cart page.
- **Expected Result**: Cart persists with the added product (per nopCommerce design).

### Test Case 10
- **Test Case ID**: TC_CART_10
- **Description**: Invalid cart operations (empty cart checkout)
- **Preconditions**: User is logged in with an empty cart.
- **Test Steps**:
  1. Open the Shopping Cart page.
  2. Attempt to click the "Checkout" button.
- **Expected Result**: System blocks checkout and shows "Your shopping cart is empty!"

## Part 2: Bug Report Writing for Checkout Page Issue
### Bug Report
- **Bug ID**: BUG_CHECKOUT_01
- **Title**: Valid Coupon Code Rejected as Invalid on Checkout Page
- **Steps to Reproduce**:
  1. Navigate to the nopCommerce Demo Store[](https://demo.nopcommerce.com/) as a guest or logged-in user.
  2. Add any product to the cart (e.g., "Apple MacBook Pro 13-inch").
  3. Navigate to the Shopping Cart page and click "Checkout".
  4. On the Checkout page, enter the valid coupon code "WELCOME10" in the discount code field.
  5. Click "Apply Coupon".
- **Expected Result**: Coupon is accepted, and a 10% discount is applied to the order total.
- **Actual Result**: System shows an error message: "Invalid coupon."
- **Severity**: High (impacts customer purchase and revenue).
- **Priority**: Critical (needs immediate fix as it blocks the discount feature).

## Part 3: Test Data Design for Order History Module
### Test Data 1
- **Test Data ID**: TD_ORDER_01
- **User**: User A
- **Order Details**: Product: Apple MacBook Pro 13-inch (Qty: 1, Price: $1,800.00, Date: 12-Sep-2025)
- **Expected Result**: Order history shows correct product, price, quantity, and date.

### Test Data 2
- **Test Data ID**: TD_ORDER_02
- **User**: User A
- **Order Details**: Product: HTC One M8 Android L 5.0 Lollipop (Qty: 2, Price: $24.99 each, Date: 13-Sep-2025)
- **Expected Result**: Multiple orders shown with correct details for User A.

### Test Data 3
- **Test Data ID**: TD_ORDER_03
- **User**: User B
- **Order Details**: Product: Nikon D5500 DSLR (Qty: 3, Price: $699.00 each, Date: 14-Sep-2025)
- **Expected Result**: Separate user order history displayed correctly for User B.

### Test Data 4
- **Test Data ID**: TD_ORDER_04
- **User**: User A
- **Order Details**: Product: Apple MacBook Pro 13-inch (Returned, Refund processed)
- **Expected Result**: Order marked as "Returned/Refunded" with correct status.

### Test Data 5
- **Test Data ID**: TD_ORDER_05
- **User**: User C
- **Order Details**: Product: Lenovo IdeaCentre 600 All-in-One PC (Qty: 1, Price: $500.00, Date: 15-Sep-2025) + Product: Adidas Consortium Campus 80s Running Shoes (Qty: 1, Price: $45.00)
- **Expected Result**: Multiple items in a single order correctly displayed.

## Part 4: Exploratory Testing for Search & Filter Feature
### Scenario 1: Search by Exact Product Name
- **Description**: Search for "Apple MacBook Pro 13-inch" using the search bar.
- **Importance**: Ensures users can quickly find products with exact matches, critical for efficient navigation.

### Scenario 2: Search by Partial Keyword
- **Description**: Search for "MacBook" or "Nikon" to test partial matches.
- **Importance**: Verifies fuzzy search capability, allowing users to find products despite incomplete input.

### Scenario 3: Apply Multiple Filters (Category + Price Range + Brand)
- **Description**: Use Advanced Search to filter by category (e.g., Electronics), price range ($0–$500), and manufacturer (e.g., Apple).
- **Importance**: Validates that combined filters narrow results correctly without errors.

### Scenario 4: Search with Invalid/No Results
- **Description**: Search for "xyz123" in the search bar.
- **Importance**: Ensures the system handles invalid searches gracefully, displaying "No products were found."

### Scenario 5: Performance Testing with Large Search Results
- **Description**: Search for a broad term like "computer" and observe load time for results.
- **Importance**: Ensures search results load within acceptable time (<3 seconds), critical for user experience.
