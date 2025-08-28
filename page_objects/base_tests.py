import time
import random
import logging
from traceback import print_stack
from selenium.webdriver.common.by import By
from page_objects import page_locators as locators
from colorama import Fore,Style
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from page_objects.page_locators import LOGIN_USERNAME
from utilities.custom_logger import LogGen as cl


class baseTest():
    log = cl.loggen()

    def login(self):
        self.element_send_keys('standard_user', locators.LOGIN_USERNAME)
        self.element_send_keys('secret_sauce',locators.LOGIN_PASSWORD)
        self.element_click(locators.LOGIN_BUTTON)
        self.log.info(Fore.GREEN + '✅ Login Successful' + Style.RESET_ALL)

    def get_by_type(self, locator_type):
        locator_type = locator_type.lower()
        if locator_type == 'id':
            return By.ID
        elif locator_type == 'xpath':
            return By.XPATH
        elif locator_type == 'css':
            return By.CSS_SELECTOR
        elif locator_type == 'class':
            return By.CLASS_NAME
        else:
            self.log.error(Fore.RED + f"❌ Locator type {locator_type} not correct/supported" + Style.RESET_ALL)
        return False

    def wait_for_element(self, locator, locator_type='xpath', timeout=10, condition=EC.presence_of_element_located):
        try:
            by_type = self.get_by_type(locator_type)
            if by_type is None:
                return None
            element = WebDriverWait(self.driver, timeout).until(
                condition((by_type, locator))
            )
            self.log.info(Fore.GREEN + f"✅ Element ready: {locator} (type: {locator_type})" + Style.RESET_ALL)
            return element
        except Exception as e:
            self.log.error(
                Fore.RED + f"❌ Element not found/ready: {locator} (type: {locator_type}) | Error: {str(e)}" + Style.RESET_ALL)
            print_stack()
            raise

    def element_click(self, locator, locator_type='xpath', timeout=10):
        element = self.wait_for_element(locator, locator_type, timeout, EC.element_to_be_clickable)
        if element:
            try:
                element.click()
                self.log.info(Fore.GREEN + f"✅ Clicked element: {locator} (type: {locator_type})" + Style.RESET_ALL)
            except Exception as e:
                self.log.error(Fore.RED + f"❌ Failed to click element: {locator} | Error: {str(e)}" + Style.RESET_ALL)
                print_stack()
                raise

    def element_send_keys(self, data, locator, locator_type='xpath', timeout=10):
        element = self.wait_for_element(locator, locator_type, timeout, EC.presence_of_element_located)
        if element:
            try:
                element.clear()  # prevents overlapping text
                element.send_keys(data)
                self.log.info(Fore.GREEN + f"✅ Sent data to element: {locator} (type: {locator_type})" + Style.RESET_ALL)
            except Exception as e:
                self.log.error(Fore.RED + f"❌ Failed to send data: {locator} | Error: {str(e)}" + Style.RESET_ALL)
                print_stack()

    def element_get_text(self, locator, locator_type='xpath', timeout=10):
        element = self.wait_for_element(locator, locator_type, timeout, EC.visibility_of_element_located)
        if element:
            try:
                text = element.text.strip()
                self.log.info(Fore.GREEN + f"✅ Fetched text from element: {locator} (type: {locator_type}) | Text: '{text}'" + Style.RESET_ALL)
                return text
            except Exception as e:
                self.log.error(Fore.RED + f"❌ Failed to get text from element: {locator} | Error: {str(e)}" + Style.RESET_ALL)
                print_stack()
                return None

    def product_add_to_cart(self):
        random_number = random.randrange(1,6)
        if random_number == 1:
            self.element_click(locators.PRODUCT1_BACKPACK_ADD_TO_CART)
        elif random_number == 2:
            self.element_click(locators.PRODUCT2_BIKE_LIGHT_ADD_TO_CART)
        elif random_number == 3:
            self.element_click(locators.PRODUCT3_BOLT_TSHIRT_ADD_TO_CART)
        elif random_number == 4:
            self.element_click(locators.PRODUCT4_FLEECE_JACKET_ADD_TO_CART)
        elif random_number == 5:
            self.element_click(locators.PRODUCT5_ONESIE_ADD_TO_CART)
        else:
            self.element_click(locators.PRODUCT6_RED_TSHIRT_ADD_TO_CART)
        self.log.info("******* Product added to card -> Success *******")

    def go_to_cart(self):
        self.element_click(locators.GO_TO_CART)

    def checkout(self):
        self.element_click(locators.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.element_click(locators.CONTINUE_SHOPPING_BUTTON)

    def remove_product(self):
        self.element_click(locators.REMOVE_BUTTON)

    def enter_first_name(self):
        self.element_send_keys('Sachin', locators.FIRST_NAME)

    def enter_last_name(self):
        self.element_send_keys('Tendulkar', locators.LAST_NAME)

    def enter_postal_code(self):
        self.element_send_keys('110001', locators.POSTAL_CODE)

    def continue_to_checkout(self):
        self.element_click(locators.CONTINUE)

    def finish_shopping(self):
        self.element_click(locators.FINISH_BUTTON)

    def cancel_shopping(self):
        self.element_click(locators.CANCEL_BUTTON)

    def back_to_home(self):
        self.element_click(locators.BACK_TO_HOME)




