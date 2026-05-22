from django.contrib.auth import authenticate
from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.response import Response
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from core.jwt import MyTokenObtainPairSerializer

from core.serializers.role_serializers import (
    RoleSerializer,
    CreateRoleSerializer,
    UpdateRoleSerializer,
)
from core.utils import global_response_errors
from core.models import Role

