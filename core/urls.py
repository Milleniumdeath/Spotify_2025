from django.contrib import admin
from django.urls import path
from main.models import *
from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('singers/', SingerAPIView.as_view()),
    path('albom/', AlbomAPIView.as_view()),
    path('songs/', SongAPIView.as_view()),

    # path('subscriptions/', SubscriptionAPIView.as_view()),
    # path('movies/<int:pk>', MovieRetrieveUpdateDeleteAPIView.as_view()),
    # path('subscriptions/<int:pk>', SubscriptionRetrieveAPIView.as_view()),
]