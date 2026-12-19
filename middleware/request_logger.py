import time
from flask import g, request


def register_middleware(app):

    @app.before_request
    def request_middleware():
        g.start_time = time.time()

        print("\n--- Incoming Request ---")
        print("Method:", request.method)
        print("URL:", request.path)

    @app.after_request
    def response_middleware(response):
        duration = time.time() - g.start_time

        print("--- Outgoing Response ---")
        print("Status Code:", response.status_code)
        print("Processing Time:", round(duration, 4), "seconds")
        print("-------------------------\n")

        return response