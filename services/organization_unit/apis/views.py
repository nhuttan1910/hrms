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

from core.models import OrganizationUnit, WorkShift
from core.serializers.work_shift_serializers import WorkShiftSerializer, CreateWorkShiftSerializer, UpdateWorkShiftSerializer

from core.serializers.organization_serializers import OrganizationUnitSerializer, CreateOrganizationUnitSerializer, UpdateOrganizationUnitSerializer
from .documents import (
    list_organization_unit_document,
    retrieve_organization_unit_document,
    create_organization_unit_document,
    update_organization_unit_document,
    delete_organization_unit_document,
    list_work_shift_document,
    retrieve_work_shift_document,
    create_work_shift_document,
    update_work_shift_document,
    delete_work_shift_document,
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

class OrganizationUnitViewSet(viewsets.ViewSet, _BaseViewSet):
    @extend_schema(**list_organization_unit_document)
    def list(self, request):
        organization_units = OrganizationUnit.objects.filter(is_active=True)
        serializer = OrganizationUnitSerializer(organization_units, many=True)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status = status.HTTP_200_OK
        )
    
    @extend_schema(**retrieve_organization_unit_document)
    def retrieve(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = OrganizationUnitSerializer(organization_unit)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status=status.HTTP_200_OK
        )
    
    @extend_schema(**create_organization_unit_document)
    def create(self, request):
        serializer = CreateOrganizationUnitSerializer(data=request.data)
        if serializer.is_valid():
            organization_unit = serializer.save()
            response_serializer = OrganizationUnitSerializer(organization_unit)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**update_organization_unit_document)
    def update(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateOrganizationUnitSerializer(organization_unit, data=request.data, partial=True)
        if serializer.is_valid():
            organization_unit = serializer.save()
            response_serializer = OrganizationUnitSerializer(organization_unit)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**delete_organization_unit_document)
    def destroy(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit.delete()
        return Response(
            {
                "status": True,
                "message": "Organization unit has been deleted successfully!"
            }, status=status.HTTP_200_OK
        )
    
class WorkShiftViewSet(viewsets.ViewSet, _BaseViewSet):
    model = WorkShift
    @extend_schema(**list_work_shift_document)
    def list(self, request):
        work_shifts = WorkShift.objects.filter(is_active=True)
        serializer = WorkShiftSerializer(work_shifts, many=True)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status = status.HTTP_200_OK
        )
    
    @extend_schema(**retrieve_work_shift_document)
    def retrieve(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        work_shift, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = WorkShiftSerializer(work_shift)
        return Response(
            {
                "status": True,
                "data": serializer.data,
            }, status=status.HTTP_200_OK
        )
    
    @extend_schema(**create_work_shift_document)
    def create(self, request):
        serializer = CreateWorkShiftSerializer(data=request.data)
        if serializer.is_valid():
            work_shift = serializer.save()
            response_serializer = WorkShiftSerializer(work_shift)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**update_work_shift_document)
    def update(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        work_shift, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateWorkShiftSerializer(work_shift, data=request.data, partial=True)
        if serializer.is_valid():
            work_shift = serializer.save()
            response_serializer = WorkShiftSerializer(work_shift)
            return Response(
                {
                    "status": True,
                    "data": response_serializer.data,
                }, status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)
    
    @extend_schema(**delete_work_shift_document)
    def destroy(self, request, pk=None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        work_shift, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        work_shift.delete()
        return Response(
            {
                "status": True,
                "message": "Work shift has been deleted successfully!"
            }
        )