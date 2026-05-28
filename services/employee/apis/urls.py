from django.urls import include, path
from rest_framework import routers

from .views import (
    EmployeeViewSet,
)


router = routers.DefaultRouter()
router.register(r"v1/employees", EmployeeViewSet, basename="employee")

urlpatterns = [
    path(r"", include(router.urls)),
]
