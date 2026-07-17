from django.db import connection
from django.http import JsonResponse


def api_overview(request):
    return JsonResponse(
        {
            "service": "Bookstore API",
            "status": "online",
            "endpoints": {
                "products": "/api/product/",
                "categories": "/api/category/",
                "orders": "/api/order/",
                "token": "/api/token/",
                "health": "/health/",
            },
        }
    )


def health_check(request):
    try:
        connection.ensure_connection()
    except Exception:
        return JsonResponse(
            {"status": "unhealthy", "database": "unavailable"},
            status=503,
        )

    return JsonResponse({"status": "healthy", "database": "connected"})
