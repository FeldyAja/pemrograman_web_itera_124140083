def includeme(config):
    """Mendaftarkan seluruh rute aplikasi."""
    config.add_route('home', '/')
    config.add_route('api_v1.products', '/api/v1/products')
    config.add_route('api_v1.product', r'/api/v1/products/{id:\d+}')