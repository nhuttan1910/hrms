from django.urls import include, path
from rest_framework import routers

from .views import (
    OrganizationUnitViewSet,
    WorkShiftViewSet,
)


router = routers.DefaultRouter()
router.register(r"v1/organization_units", OrganizationUnitViewSet, basename="organization_unit")
router.register(r"v1/work_shifts", WorkShiftViewSet, basename="work_shift")

urlpatterns = [
    path(r"", include(router.urls)),
]
