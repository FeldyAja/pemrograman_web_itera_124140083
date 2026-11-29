from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home_view(request):
    """Endpoint dasar untuk memastikan layanan berjalan."""
    return {'status': 'ok', 'service': 'ProductsAPI'}