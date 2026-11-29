from typing import List, Optional
from ..models.product import Product


class ProductService:
    """Service yang berisi logika bisnis untuk produk."""

    @staticmethod
    def get_all_products(dbsession) -> List[Product]:
        """Mengambil semua produk yang aktif."""
        return dbsession.query(Product).filter(Product.is_active == True).all()  # noqa: E712

    @staticmethod
    def get_product_by_id(dbsession, product_id: int) -> Optional[Product]:
        """Mengambil produk berdasarkan ID."""
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_product_by_sku(dbsession, sku: str) -> Optional[Product]:
        """Mengambil produk berdasarkan SKU."""
        return dbsession.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create_product(dbsession, product_data: dict) -> Product:
        """Membuat produk baru."""
        product = Product(**product_data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update_product(dbsession, product: Product, update_data: dict) -> Product:
        """Memperbarui data produk yang sudah ada."""
        for field, value in update_data.items():
            setattr(product, field, value)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def delete_product(dbsession, product: Product) -> None:
        """Soft delete: produk dinonaktifkan, bukan dihapus dari database."""
        product.is_active = False
        dbsession.add(product)
        dbsession.flush()