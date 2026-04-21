from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/forums/(?P<company_slug>\w+)/$', consumers.ForumConsumer.as_asgi()),
]
