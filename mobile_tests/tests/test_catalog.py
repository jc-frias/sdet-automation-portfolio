# test_catalog.py

import pytest
from pages.catalog_page import CatalogPage
from pages.product_details_page import ProductDetailsPage


@pytest.mark.smoke
@pytest.mark.parametrize("index",[0,
                                  pytest.param(1, marks=pytest.mark.xfail(
                                      reason="App crashes when opening second item", strict=True)),
                                  2,3])
def test_catalog(driver, index):
    catalog_page = CatalogPage(driver)

    product_name = catalog_page.get_product_name(index)
    catalog_page.open_product(index)

    product_details_page = ProductDetailsPage(driver)
    details_name = product_details_page.get_product_name()

    assert product_name == details_name, f"Product name does not match, got: {details_name}; Expected: {product_name}"


@pytest.mark.smoke
def test_scroll(driver):
    catalog_page = CatalogPage(driver)
    reached_bottom = catalog_page.scroll_catalog()

    assert reached_bottom, "Bottom was not reached within the scroll limit"


def test_scroll_to_product(driver):
    product_name = "Test.allTheThings() T-Shirt (yellow)"
    catalog_page = CatalogPage(driver)
    found = catalog_page.scroll_to_product(product_name)
    assert found, f"{product_name} item was not found in the catalog."


@pytest.mark.xfail(reason="App crashes when opening last item", strict=True)
def test_open_last_product_by_name(driver):
    product_name = "Test.allTheThings() T-Shirt (turquoise)"

    catalog_page = CatalogPage(driver)
    catalog_page.open_product_by_name(product_name)

    product_details_page = ProductDetailsPage(driver)
    details_name = product_details_page.get_product_name()
    assert product_name == details_name, f"Product name does not match, got: {details_name}; Expected: {product_name}"

@pytest.mark.parametrize("product", range(4))
@pytest.mark.parametrize("stars", range(1,6))
def test_submit_a_review(driver, product, stars):
    catalog_page = CatalogPage(driver)
    catalog_page.submit_review(product, stars)
    assert catalog_page.review_pop_appears(), "Pop up did not open when submitted a review"
    assert catalog_page.review_pop_up_closes(), "Pop up did not close after tapping continue"