import time
import logging

# Use Python's built-in logging — output goes to the console by default
logger = logging.getLogger('academics.api')


class APIRequestLoggingMiddleware:
    """
    Custom middleware that logs every request hitting /api/.
    Logs: method, path, response status code, and total duration in ms.
    """

    def __init__(self, get_response):
        # Django calls __init__ once at startup
        self.get_response = get_response

    def __call__(self, request):
        # Only log paths that start with /api/
        if request.path.startswith('/api/'):
            start_time = time.time()

            # Pass the request down the middleware chain to the view
            response = self.get_response(request)

            duration_ms = (time.time() - start_time) * 1000

            logger.info(
                f"[API] {request.method} {request.path} "
                f"-> {response.status_code} "
                f"({duration_ms:.2f}ms)"
            )
            return response

        # Non-API requests pass through untouched
        return self.get_response(request)
