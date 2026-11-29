from products_api.models.product import Product


def test_product_model(dbsession):
    """Menguji pembuatan model Product beserta nilai bawaannya."""
    product = Product(
        name='Test Product',
        price=10.99,
        sku='TEST123',
    )
    dbsession.add(product)
    dbsession.flush()

    # id dan created_at terisi otomatis, is_active bernilai True secara default
    assert product.id is not None
    assert product.created_at is not None
    assert product.is_active is True