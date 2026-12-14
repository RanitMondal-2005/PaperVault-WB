"""
A WSGI file (Web Server Gateway Interface) acts as the bridge between PythonAnywhere's web server (which handles incoming browser requests over the internet) and your Django application.
Because web server like Nginx or Apache (which receives the browser's request over the internet) is written in C and only understands raw HTTP network traffic, static files (HTML, CSS, images), and how to pass requests to external programs. It doesn't have a Python interpreter built into it, nor does it know anything about Django's urls.py, views.py, or models.py.
When someone visits papervaultwb.pythonanywhere.com, as the web server does not know how to run your Django code, it only knows how to talk to a Python callable named application inside that WSGI file.
So,
Web Server (Nginx / Apache)- THE FRONT DESK HOST : Handles TCP/TLS connections, parses raw incoming HTTP requests, serves static assets directly from disk (CSS, JS, media), and proxies dynamic requests over a Unix socket or TCP port to an application server (such as uWSGI or Gunicorn on PythonAnywhere).

WSGI Server & Interface (PEP 3333)- THE WAITER : translates the customer's order into a standard format the chef understands (application), and carries the finished meal back out to the host.

Django Application (WSGIHandler) - THE CHEF OF THE KITCHEN : knows Python and how to cook and connect all pages, but doesn't speak directly to customers at the front door.

### NOTE: ACTUAL CODE OF THIS IS WRITTEN IN PYTHON ANWYWHERE FILES ONLY, NOT HERE AS WE WANT TO KEEP THIS PLACE FLEXIBLE.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wb_papers.settings')

application = get_wsgi_application()
