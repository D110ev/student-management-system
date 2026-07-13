from django.urls import path
from .views import StudentListCreateAPI, StudentRetrieveUpdateDestroyAPI


urlpatterns = [
    path('students/', StudentListCreateAPI.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentRetrieveUpdateDestroyAPI.as_view(), name='student-detail'),
]
