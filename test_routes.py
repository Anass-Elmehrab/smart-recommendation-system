import os
import django
from django.test import Client

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "smartrec_project.settings")
django.setup()

c = Client()
routes = [
    '/',
    '/dashboard/',
    '/login/',
    '/register/',
    '/error_404/',
    '/admin_analytics/',
    '/profile_settings/',
    '/content_detail/',
    '/onboarding/',
    '/trending/'
]

all_passed = True
for route in routes:
    response = c.get(route)
    if response.status_code == 200:
        print(f"SUCCESS: {route} loaded fine.")
    else:
        print(f"ERROR: {route} returned {response.status_code}")
        all_passed = False

if all_passed:
    print("All routes passed with 200 OK.")
