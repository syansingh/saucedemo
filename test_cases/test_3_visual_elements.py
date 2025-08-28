import pytest
from selenium.common import NoSuchElementException
from colorama import Fore,Style
from page_objects.base_tests import baseTest
from page_objects import page_locators as locators
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.usefixtures("browser")
class TestProductVisualElements(baseTest):

    PRODUCTS = {
        "Product1": [
            ('item Name', locators.PRODUCT1_BACKPACK_ITEM_NAME),
            ('item description', locators.PRODUCT1_BACKPACK_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT1_BACKPACK_IMAGE),
            ('price', locators.PRODUCT1_BACKPACK_PRICE),
            ('add to cart', locators.PRODUCT1_BACKPACK_ADD_TO_CART)
        ],

        "Product2": [
            ('item Name', locators.PRODUCT2_BIKE_LIGHT_ITEM_NAME),
            ('item description', locators.PRODUCT2_BIKE_LIGHT_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT2_BIKE_LIGHT_IMAGE),
            ('price', locators.PRODUCT2_BIKE_LIGHT_PRICE),
            ('add to cart', locators.PRODUCT2_BIKE_LIGHT_ADD_TO_CART)
        ],

        "Product3": [
            ('item Name', locators.PRODUCT3_BOLT_TSHIRT_ITEM_NAME),
            ('item description', locators.PRODUCT3_BOLT_TSHIRT_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT3_BOLT_TSHIRT_IMAGE),
            ('price', locators.PRODUCT3_BOLT_TSHIRT_PRICE),
            ('add to cart', locators.PRODUCT3_BOLT_TSHIRT_ADD_TO_CART)
        ],

        "Product4": [
            ('item Name', locators.PRODUCT4_FLEECE_JACKET_ITEM_NAME),
            ('item description', locators.PRODUCT4_FLEECE_JACKET_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT4_FLEECE_JACKET_IMAGE),
            ('price', locators.PRODUCT4_FLEECE_JACKET_PRICE),
            ('add to cart', locators.PRODUCT4_FLEECE_JACKET_ADD_TO_CART)
        ],

        "Product5": [
            ('item Name', locators.PRODUCT5_ONESIE_ITEM_NAME),
            ('item description', locators.PRODUCT5_ONESIE_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT5_ONESIE_IMAGE),
            ('price', locators.PRODUCT5_ONESIE_PRICE),
            ('add to cart', locators.PRODUCT5_ONESIE_ADD_TO_CART)
        ],

        "Product6": [
            ('item Name', locators.PRODUCT6_RED_TSHIRT_ITEM_NAME),
            ('item description', locators.PRODUCT6_RED_TSHIRT_JACKET_ITEM_DESCRIPTION),
            ('image', locators.PRODUCT6_RED_TSHIRT_IMAGE),
            ('price', locators.PRODUCT6_RED_TSHIRT_PRICE),
            ('add to cart', locators.PRODUCT6_RED_TSHIRT_ADD_TO_CART)
        ]
    }

    @pytest.mark.regression
    def test_all_products_visibility(self):
        self.login()

        for product_name, locators_list in self.PRODUCTS.items():
            for name, locator in locators_list:
                try:
                    #element = self.wait_for_element(locator)
                    element = self.wait_for_element(locator, condition=EC.visibility_of_element_located)
                    self.log.info(Fore.GREEN + f"✅ {product_name}: {name} is visible" + Style.RESET_ALL)
                    assert element.is_displayed(), f"{product_name}: {name} is not displayed"
                except Exception as e:
                    self.log.error(Fore.RED + f"❌ {product_name}: {name} validation failed | Error: {str(e)}" + Style.RESET_ALL)
                    assert False, f"{product_name}: {name} is not displayed"

        self.log.info(Fore.CYAN + '✅ Product Visibility Passed' + Style.RESET_ALL)
