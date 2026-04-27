from django.urls import path
from prediction_app.views import landing, predict

urlpatterns = [
    path('', landing, name='home'),        # Page 1: Home
    path('predict', predict, name='predict'), # Page 2: Form & Results
]