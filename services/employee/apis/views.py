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

from core.utils import global_response_errors

from core.models import Employee

from core.serializers.employee_serializers import EmployeeSerializer, CreateEmployeeSerializer
from .documents import (
    list_employee_document,
    retrieve_employee_document,
    create_employee_document,
    update_employee_document,
    delete_employee_document,
)

class _BaseViewSet:
    def get_id(self, pk):
        if not pk or not pk.isdigit():
            return None, {
                "status": False,
                "message": "Invalid ID. ID must be integer value !"
            }
        return int(pk), None

    def get_object(self, pk):
        try:
            return self.model.objects.get(id=pk), None
        except self.model.DoesNotExist:
            return None, {
                "status": False,
                "message": f"{self.model.__name__} with ID {pk} does not exist!"
            }

class EmployeeViewSet(viewsets.ViewSet, _BaseViewSet):
    model = Employee
    @extend_schema(**list_employee_document)
    def list(self, request):
        employees = Employee.objects.filter(is_active=True)
        serializer = EmployeeSerializer(employees, many=True)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status = status.HTTP_200_OK
        )
    
    @extend_schema(**retrieve_employee_document)
    def retrieve(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EmployeeSerializer(employee)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status=status.HTTP_200_OK
        )
    
    @extend_schema(**create_employee_document)
    def create(self, request):
        serializer = CreateEmployeeSerializer(data=request.data)
        if serializer.is_valid():
            employee = serializer.save()
            response_serializer = EmployeeSerializer(employee)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**update_employee_document)
    def update(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = CreateEmployeeSerializer(employee, data=request.data, partial=True)
        if serializer.is_valid():
            employee = serializer.save()
            response_serializer = EmployeeSerializer(employee)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**delete_employee_document)
    def destroy(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee.is_active = False
        employee.save()
        return Response(
            {
                "status": True,
                "message": f"Employee with ID {pk} has been deleted successfully!"
            }, status=status.HTTP_200_OK
        )