import time
import pytest
from colorama import Fore,Style
from page_objects.base_tests import baseTest


@pytest.mark.usefixtures("browser")
class TestRemoveProductFromCart(baseTest):

    @pytest.mark.smoke
    def test_remove_from_cart(self):
        self.login()
        self.product_add_to_cart()
        self.go_to_cart()
        self.remove_product()
        self.log.info(Fore.CYAN + '✅ Remove Product Passed' + Style.RESET_ALL)