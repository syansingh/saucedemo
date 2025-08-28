import time
import pytest
from colorama import Fore,Style
from page_objects.base_tests import baseTest


@pytest.mark.usefixtures("browser")
class TestShopping(baseTest):

    @pytest.mark.smoke
    def test_shopping(self):
        self.login()
        self.product_add_to_cart()
        self.go_to_cart()
        self.checkout()
        self.enter_first_name()
        self.enter_last_name()
        self.enter_postal_code()
        self.continue_to_checkout()
        self.finish_shopping()
        self.back_to_home()
        self.log.info(Fore.CYAN + '✅ Shopping Passed' + Style.RESET_ALL)




