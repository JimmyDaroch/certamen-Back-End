from datetime import datetime


def site_info(request):
    """Provide small site-wide context: site name and current year.

    This is intentionally lightweight and coherent with the simple web shop
    (used in templates for header/footer).
    """
    return {
        'SITE_NAME': 'Mi Tienda Django',
        'CURRENT_YEAR': datetime.now().year,
    }
