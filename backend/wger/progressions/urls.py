# Django
from django.urls import path

# wger
from wger.core.views.react import ReactView


urlpatterns = [
    path('', ReactView.as_view(login_required=True), name='overview'),
    path('<int:pk>/', ReactView.as_view(login_required=True), name='detail'),
]
