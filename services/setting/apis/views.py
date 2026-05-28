from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from core.paginators import CustomPaginator
from django.contrib.contenttypes.models import ContentType

from core.serializers.employee_work_assignment_serializers import (
    EmploymentTypeSerializer,
    CreateEmploymentTypeSerializer,
    UpdateEmploymentTypeSerializer,
    EmployeeWorkAssignmentStatusSerializer,
    CreateEmployeeWorkAssignmentStatusSerializer,
    UpdateEmployeeWorkAssignmentStatusSerializer,
    JobRoleSerializer,
    CreateJobRoleSerializer,
    UpdateJobRoleSerializer,
    JobTitleSerializer,
    CreateJobTitleSerializer,
    UpdateJobTitleSerializer
)

# pyrefly: ignore [missing-import]
from core.serializers.assignment_type_serializers import (
    AssignmentTypeSerializer,
    CreateAssignmentTypeSerializer,
    UpdateAssignmentTypeSerializer,
)

from core.serializers.contract_type_status_serializers import(
    ContractTypeSerializer,
    CreateContractTypeSerializer,
    UpdateContractTypeSerializer,
    ContractStatusSerializer,
    CreateContractStatusSerializer,
    UpdateContractStatusSerializer,
)

from core.serializers.currency_serializers import (
    CurrencySerializer,
    CreateCurrencySerializer,
    UpdateCurrencySerializer,
)

from core.serializers.education_level_serializers import (
    EducationLevelSerializer,
    CreateEducationLevelSerializer,
    UpdateEducationLevelSerializer,
)

from core.serializers.employee_dependence_serializers import (
    EmployeeStatusSerializer,
    CreateEmployeeStatusSerializer,
    UpdateEmployeeStatusSerializer,
    GenderSerializer,
    CreateGenderSerializer,
    UpdateGenderSerializer,
    MaritalStatusSerializer,
    CreateMaritalStatusSerializer,
    UpdateMaritalStatusSerializer,
    NationalitySerializer,
    CreateNationalitySerializer,
    UpdateNationalitySerializer,
    EthnicitySerializer,
    CreateEthnicitySerializer,
    UpdateEthnicitySerializer,
)

from core.serializers.organization_unit_types_serializers import (
    OrganizationUnitTypeSerializer,
    CreateOrganizationUnitTypeSerializer,
    UpdateOrganizationUnitTypeSerializer,
)

from core.serializers.salary_component_serializers import (
    SalaryComponentSerializer,
    CreateSalaryComponentSerializer,
    UpdateSalaryComponentSerializer,
)

# pyrefly: ignore [missing-import]
from core.serializers.insurance_status_serializers import (
    InsuranceStatusSerializer,
    CreateInsuranceStatusSerializer,
    UpdateInsuranceStatusSerializer,
)

from core.serializers.content_type_serializers import ContentTypeSerializer

from core.utils import global_response_errors
# pyrefly: ignore [missing-import]
from core.models import (
   EmploymentType,
   JobRole,
   JobTitle,
   EmployeeWorkAssignmentStatus,
   OrganizationUnitType,
   EmployeeStatus,
   Gender,
   MaritalStatus,
   Nationality,
   Ethnicity,
   AssignmentType,
   EducationLevel,
   InsuranceStatus,
   ContractStatus,
   ContractType,
   Currency,
   SalaryComponent,
   EmployeeCustomField,
   CodeRule,
)

from core.serializers.code_rule_serializers import (
    CodeRuleSerializer,
    CreateCodeRuleSerializer,
    UpdateCodeRuleSerializer,
)
# pyrefly: ignore [missing-import]
from core.filters import (
    EmployeeWorkAssignmentStatusFilter,
    JobTitleFilter,
    JobRoleFilter,
    EmploymentTypeFilter,
    GenderFilter,
    MaritalStatusFilter,
    NationalityFilter,
    EthnicityFilter,
    AssignmentTypeFilter,
    EducationLevelFilter,
    InsuranceStatusFilter,
    ContractStatusFilter,
    ContractTypeFilter,
    CurrencyFilter,
    SalaryComponentFilter,
    OrganizationUnitTypeFilter,
    EmployeeStatusFilter

)
from apis.documents import *

from core.serializers.custom_field_serializers import (
    EmployeeCustomFieldSerializer,
    CreateEmployeeCustomFieldSerializer,
    UpdateEmployeeCustomFieldSerializer,
)

class BaseViewSet:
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

class EmploymentTypeViewSet(viewsets.ViewSet, BaseViewSet):
    model = EmploymentType

    @extend_schema(**create_employment_type_document)
    def create(self, request):
        serializer = CreateEmploymentTypeSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            employment_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employment type created successfully!",
                    "data": EmploymentTypeSerializer(employment_type, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**list_employment_type_document)
    def list(self, request):
        filter_params = request.GET.dict()
        employments = EmploymentTypeFilter(filter_params, queryset=EmploymentType.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(employments, request)
        serializer = EmploymentTypeSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)


    @extend_schema(**update_employment_type_document)
    def update(self, request, pk):

        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEmploymentTypeSerializer(
            employment_type, data=request.data, partial=True, context={"request": request}
        )

        if serializer.is_valid():
            employment_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employment type updated successfully!",
                    "data": EmploymentTypeSerializer(employment_type, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**retrieve_employment_type_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EmploymentTypeSerializer(employment_type, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Employment type retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    @extend_schema(**delete_employment_type_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employment_type.delete()
        return Response(
            {
                "status": True,
                "message": "Employment type deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class EmployeeWorkAssignmentStatusViewSet(viewsets.ViewSet, BaseViewSet):
    model = EmployeeWorkAssignmentStatus

    @extend_schema(**create_employee_work_assignment_status_document)
    def create(self, request):
        serializer = CreateEmployeeWorkAssignmentStatusSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            employee_work_assignment_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employee work assignment status created successfully!",
                    "data": EmployeeWorkAssignmentStatusSerializer(employee_work_assignment_status, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**list_employee_work_assignment_status_document)
    def list(self, request):
        filter_params = request.GET.dict()
        employments = EmployeeWorkAssignmentStatusFilter(filter_params, queryset=EmployeeWorkAssignmentStatus.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(employments, request)
        serializer = EmployeeWorkAssignmentStatusSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)


    @extend_schema(**update_employee_work_assignment_status_document)
    def update(self, request, pk):

        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_work_assignment_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEmployeeWorkAssignmentStatusSerializer(
            employee_work_assignment_status, data=request.data, partial=True, context={"request": request}
        )

        if serializer.is_valid():
            employee_work_assignment_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employee work assignment status updated successfully!",
                    "data": EmployeeWorkAssignmentStatusSerializer(employee_work_assignment_status, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**retrieve_employee_work_assignment_status_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_work_assignment_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EmployeeWorkAssignmentStatusSerializer(employee_work_assignment_status, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Employee work assignment status retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    @extend_schema(**delete_employee_work_assignment_status_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_work_assignment_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_work_assignment_status.delete()
        return Response(
            {
                "status": True,
                "message": "Employee work assignment status deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class JobRoleViewSet(viewsets.ViewSet, BaseViewSet):
    model = JobRole

    @extend_schema(**create_job_role_document)
    def create(self, request):
        serializer = CreateJobRoleSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            job_role = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Job role created successfully!",
                    "data": JobRoleSerializer(job_role, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**list_job_role_document)
    def list(self, request):
        filter_params = request.GET.dict()
        job_roles = JobRoleFilter(filter_params, queryset=JobRole.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(job_roles, request)
        serializer = JobRoleSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)


    @extend_schema(**update_job_role_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_role, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateJobRoleSerializer(job_role, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            job_role = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Job role updated successfully!",
                    "data": JobRoleSerializer(job_role, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**retrieve_job_role_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_role, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = JobRoleSerializer(job_role, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Job role retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    @extend_schema(**delete_job_role_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_role, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_role.delete()
        return Response(
            {
                "status": True,
                "message": "Job role deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class JobTitleViewSet(viewsets.ViewSet, BaseViewSet):
    model = JobTitle

    @extend_schema(**create_job_title_document)
    def create(self, request):
        serializer = CreateJobTitleSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            job_title = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Job title created successfully!",
                    "data": JobTitleSerializer(job_title, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**list_job_title_document)
    def list(self, request):
        filter_params = request.GET.dict()
        job_titles = JobTitleFilter(filter_params, queryset=JobTitle.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(job_titles, request)
        serializer = JobTitleSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)


    @extend_schema(**update_job_title_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_title, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateJobTitleSerializer(job_title, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            job_title = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Job title updated successfully!",
                    "data": JobTitleSerializer(job_title, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)


    @extend_schema(**retrieve_job_title_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_title, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = JobTitleSerializer(job_title, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Job title retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    @extend_schema(**delete_job_title_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_title, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        job_title.delete()
        return Response(
            {
                "status": True,
                "message": "Job title deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class OrganizationUnitTypeViewSet(viewsets.ViewSet, BaseViewSet):
    model = OrganizationUnitType

    @extend_schema(**create_organization_unit_type_document)
    def create(self, request):
        serializer = CreateOrganizationUnitTypeSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            organization_unit_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Organization unit type created successfully!",
                    "data": OrganizationUnitTypeSerializer(organization_unit_type, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_organization_unit_type_document)
    def list(self, request):
        filter_params = request.GET.dict()
        organization_unit_types = OrganizationUnitTypeFilter(filter_params, queryset=OrganizationUnitType.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(organization_unit_types, request)
        serializer = OrganizationUnitTypeSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_organization_unit_type_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateOrganizationUnitTypeSerializer(organization_unit_type, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            organization_unit_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Organization unit type updated successfully!",
                    "data": OrganizationUnitTypeSerializer(organization_unit_type, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_organization_unit_type_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = OrganizationUnitTypeSerializer(organization_unit_type, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Organization unit type retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_organization_unit_type_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        organization_unit_type.delete()
        return Response(
            {
                "status": True,
                "message": "Organization unit type deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class EmployeeStatusViewSet(viewsets.ViewSet, BaseViewSet):
    model = EmployeeStatus

    @extend_schema(**create_employee_status_document)
    def create(self, request):
        serializer = CreateEmployeeStatusSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            employee_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employee status created successfully!",
                    "data": EmployeeStatusSerializer(employee_status, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_employee_status_document)
    def list(self, request):
        filter_params = request.GET.dict()
        employee_statuses = EmployeeStatusFilter(filter_params, queryset=EmployeeStatus.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(employee_statuses, request)
        serializer = EmployeeStatusSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_employee_status_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEmployeeStatusSerializer(employee_status, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            employee_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Employee status updated successfully!",
                    "data": EmployeeStatusSerializer(employee_status, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_employee_status_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EmployeeStatusSerializer(employee_status, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Employee status retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_employee_status_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        employee_status.delete()
        return Response(
            {
                "status": True,
                "message": "Employee status deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class GenderViewSet(viewsets.ViewSet, BaseViewSet):
    model = Gender

    @extend_schema(**create_gender_document)
    def create(self, request):
        serializer = CreateGenderSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            gender = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Gender created successfully!",
                    "data": GenderSerializer(gender, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_gender_document)
    def list(self, request):
        filter_params = request.GET.dict()
        genders = GenderFilter(filter_params, queryset=Gender.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(genders, request)
        serializer = GenderSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_gender_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        gender, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateGenderSerializer(gender, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            gender = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Gender updated successfully!",
                    "data": GenderSerializer(gender, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_gender_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        gender, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = GenderSerializer(gender, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Gender retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_gender_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        gender, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        gender.delete()
        return Response(
            {
                "status": True,
                "message": "Gender deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class MaritalStatusViewSet(viewsets.ViewSet, BaseViewSet):
    model = MaritalStatus

    @extend_schema(**create_marital_status_document)
    def create(self, request):
        serializer = CreateMaritalStatusSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            marital_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Marital status created successfully!",
                    "data": MaritalStatusSerializer(marital_status, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_marital_status_document)
    def list(self, request):
        filter_params = request.GET.dict()
        marital_statuses = MaritalStatusFilter(filter_params, queryset=MaritalStatus.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(marital_statuses, request)
        serializer = MaritalStatusSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_marital_status_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        marital_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateMaritalStatusSerializer(marital_status, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            marital_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Marital status updated successfully!",
                    "data": MaritalStatusSerializer(marital_status, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_marital_status_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        marital_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = MaritalStatusSerializer(marital_status, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Marital status retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_marital_status_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        marital_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        marital_status.delete()
        return Response(
            {
                "status": True,
                "message": "Marital status deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class NationalityViewSet(viewsets.ViewSet, BaseViewSet):
    model = Nationality

    @extend_schema(**create_nationality_document)
    def create(self, request):
        serializer = CreateNationalitySerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            nationality = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Nationality created successfully!",
                    "data": NationalitySerializer(nationality, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_nationality_document)
    def list(self, request):
        filter_params = request.GET.dict()
        nationalities = NationalityFilter(filter_params, queryset=Nationality.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(nationalities, request)
        serializer = NationalitySerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_nationality_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        nationality, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateNationalitySerializer(nationality, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            nationality = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Nationality updated successfully!",
                    "data": NationalitySerializer(nationality, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_nationality_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        nationality, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = NationalitySerializer(nationality, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Nationality retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_nationality_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        nationality, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        nationality.delete()
        return Response(
            {
                "status": True,
                "message": "Nationality deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class EthnicityViewSet(viewsets.ViewSet, BaseViewSet):
    model = Ethnicity

    @extend_schema(**create_ethnicity_document)
    def create(self, request):
        serializer = CreateEthnicitySerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            ethnicity = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Ethnicity created successfully!",
                    "data": EthnicitySerializer(ethnicity, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_ethnicity_document)
    def list(self, request):
        filter_params = request.GET.dict()
        ethnicities = EthnicityFilter(filter_params, queryset=Ethnicity.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(ethnicities, request)
        serializer = EthnicitySerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_ethnicity_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        ethnicity, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEthnicitySerializer(ethnicity, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            ethnicity = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Ethnicity updated successfully!",
                    "data": EthnicitySerializer(ethnicity, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_ethnicity_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        ethnicity, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EthnicitySerializer(ethnicity, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Ethnicity retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_ethnicity_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        ethnicity, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        ethnicity.delete()
        return Response(
            {
                "status": True,
                "message": "Ethnicity deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class AssignmentTypeViewSet(viewsets.ViewSet, BaseViewSet):
    model = AssignmentType

    @extend_schema(**create_assignment_type_document)
    def create(self, request):
        serializer = CreateAssignmentTypeSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            assignment_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Assignment type created successfully!",
                    "data": AssignmentTypeSerializer(assignment_type, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_assignment_type_document)
    def list(self, request):
        filter_params = request.GET.dict()
        assignment_types = AssignmentTypeFilter(filter_params, queryset=AssignmentType.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(assignment_types, request)
        serializer = AssignmentTypeSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_assignment_type_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        assignment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateAssignmentTypeSerializer(assignment_type, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            assignment_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Assignment type updated successfully!",
                    "data": AssignmentTypeSerializer(assignment_type, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_assignment_type_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        assignment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = AssignmentTypeSerializer(assignment_type, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Assignment type retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_assignment_type_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        assignment_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        assignment_type.delete()
        return Response(
            {
                "status": True,
                "message": "Assignment type deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class EducationLevelViewSet(viewsets.ViewSet, BaseViewSet):
    model = EducationLevel

    @extend_schema(**create_education_level_document)
    def create(self, request):
        serializer = CreateEducationLevelSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            education_level = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Education level created successfully!",
                    "data": EducationLevelSerializer(education_level, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_education_level_document)
    def list(self, request):
        filter_params = request.GET.dict()
        education_levels = EducationLevelFilter(filter_params, queryset=EducationLevel.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(education_levels, request)
        serializer = EducationLevelSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_education_level_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        education_level, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEducationLevelSerializer(education_level, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            education_level = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Education level updated successfully!",
                    "data": EducationLevelSerializer(education_level, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_education_level_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        education_level, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = EducationLevelSerializer(education_level, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Education level retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_education_level_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        education_level, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        education_level.delete()
        return Response(
            {
                "status": True,
                "message": "Education level deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class InsuranceStatusViewSet(viewsets.ViewSet, BaseViewSet):
    model = InsuranceStatus

    @extend_schema(**create_insurance_status_document)
    def create(self, request):
        serializer = CreateInsuranceStatusSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            insurance_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Insurance status created successfully!",
                    "data": InsuranceStatusSerializer(insurance_status, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_insurance_status_document)
    def list(self, request):
        filter_params = request.GET.dict()
        insurance_statuses = InsuranceStatusFilter(filter_params, queryset=InsuranceStatus.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(insurance_statuses, request)
        serializer = InsuranceStatusSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_insurance_status_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        insurance_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateInsuranceStatusSerializer(insurance_status, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            insurance_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Insurance status updated successfully!",
                    "data": InsuranceStatusSerializer(insurance_status, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_insurance_status_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        insurance_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = InsuranceStatusSerializer(insurance_status, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Insurance status retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_insurance_status_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        insurance_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        insurance_status.delete()
        return Response(
            {
                "status": True,
                "message": "Insurance status deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class ContractTypeViewSet(viewsets.ViewSet, BaseViewSet):
    model = ContractType

    @extend_schema(**create_contract_type_document)
    def create(self, request):
        serializer = CreateContractTypeSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            contract_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Contract type created successfully!",
                    "data": ContractTypeSerializer(contract_type, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_contract_type_document)
    def list(self, request):
        filter_params = request.GET.dict()
        contract_types = ContractTypeFilter(filter_params, queryset=ContractType.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(contract_types, request)
        serializer = ContractTypeSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_contract_type_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateContractTypeSerializer(contract_type, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            contract_type = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Contract type updated successfully!",
                    "data": ContractTypeSerializer(contract_type, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_contract_type_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = ContractTypeSerializer(contract_type, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Contract type retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_contract_type_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_type.delete()
        return Response(
            {
                "status": True,
                "message": "Contract type deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class ContractStatusViewSet(viewsets.ViewSet, BaseViewSet):
    model = ContractStatus

    @extend_schema(**create_contract_status_document)
    def create(self, request):
        serializer = CreateContractStatusSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            contract_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Contract status created successfully!",
                    "data": ContractStatusSerializer(contract_status, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_contract_status_document)
    def list(self, request):
        filter_params = request.GET.dict()
        contract_statuses = ContractStatusFilter(filter_params, queryset=ContractStatus.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(contract_statuses, request)
        serializer = ContractStatusSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_contract_status_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateContractStatusSerializer(contract_status, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            contract_status = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Contract status updated successfully!",
                    "data": ContractStatusSerializer(contract_status, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_contract_status_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = ContractStatusSerializer(contract_status, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Contract status retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_contract_status_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_status, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        contract_status.delete()
        return Response(
            {
                "status": True,
                "message": "Contract status deleted successfully!"
            },
            status=status.HTTP_200_OK
        )

class CurrencyViewSet(viewsets.ViewSet, BaseViewSet):
    model = Currency

    @extend_schema(**create_currency_document)
    def create(self, request):
        serializer = CreateCurrencySerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            currency = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Currency created successfully!",
                    "data": CurrencySerializer(currency, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_currency_document)
    def list(self, request):
        filter_params = request.GET.dict()
        currencies = CurrencyFilter(filter_params, queryset=Currency.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(currencies, request)
        serializer = CurrencySerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_currency_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        currency, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateCurrencySerializer(currency, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            currency = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Currency updated successfully!",
                    "data": CurrencySerializer(currency, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_currency_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        currency, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = CurrencySerializer(currency, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Currency retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_currency_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        currency, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        currency.delete()
        return Response(
            {
                "status": True,
                "message": "Currency deleted successfully!"
            },
            status=status.HTTP_200_OK
        )


class SalaryComponentViewSet(viewsets.ViewSet, BaseViewSet):
    model = SalaryComponent

    @extend_schema(**create_salary_component_document)
    def create(self, request):
        serializer = CreateSalaryComponentSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            salary_component = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Salary component created successfully!",
                    "data": SalaryComponentSerializer(salary_component, context={"request": request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_salary_component_document)
    def list(self, request):
        filter_params = request.GET.dict()
        salary_components = SalaryComponentFilter(filter_params, queryset=SalaryComponent.objects.all()).qs
        paginator = CustomPaginator()
        page = paginator.paginate_queryset(salary_components, request)
        serializer = SalaryComponentSerializer(page, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(**update_salary_component_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        salary_component, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateSalaryComponentSerializer(salary_component, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            salary_component = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Salary component updated successfully!",
                    "data": SalaryComponentSerializer(salary_component, context={"request": request}).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**retrieve_salary_component_document)
    def retrieve(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        salary_component, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = SalaryComponentSerializer(salary_component, context={"request": request})
        return Response(
            {
                "status": True,
                "message": "Salary component retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**delete_salary_component_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        salary_component, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        salary_component.delete()
        return Response(
            {
                "status": True,
                "message": "Salary component deleted successfully!"
            },
            status=status.HTTP_200_OK
        )

class CustomFieldViewSet(viewsets.ViewSet, BaseViewSet):
    model = EmployeeCustomField

    @extend_schema(**create_custom_field_document)
    def create(self, request):
        serializer = CreateEmployeeCustomFieldSerializer(data=request.data)
        if serializer.is_valid():
            custom_field = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Custom field created successfully!",
                    "data": EmployeeCustomFieldSerializer(custom_field).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**list_custom_field_document)
    def list(self, request):
        custom_fields = EmployeeCustomField.objects.all()
        serializer = EmployeeCustomFieldSerializer(custom_fields, many=True)
        return Response(
            {
                "status": True,
                "message": "Custom fields retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**update_custom_field_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        custom_field, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateEmployeeCustomFieldSerializer(custom_field, data=request.data, partial=True)
        if serializer.is_valid():
            custom_field = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Custom field updated successfully!",
                    "data": EmployeeCustomFieldSerializer(custom_field).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

class ContentTypeViewSet(viewsets.ViewSet, BaseViewSet):
    model = ContentType

    def list(self, request):
        content_types = ContentType.objects.filter(app_label="core")
        serializer = ContentTypeSerializer(content_types, many=True)
        return Response(
            {
                "status": True,
                "message": "Content types retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @action(methods = ["get"], detail=True, url_path="custom_fields")
    def get_custom_fields(self, request, pk = None):
        pk, error_response = self.get_id(self.kwargs.get("pk"))
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        content_type, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        custom_fields = EmployeeCustomField.objects.filter(content_type=content_type, is_active=True)
        serializer = EmployeeCustomFieldSerializer(custom_fields, many=True)
        return Response(
            {
                "status": True,
                "message": "Custom fields retrieved successfully!",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

class CodeRuleViewSet(viewsets.ViewSet, BaseViewSet):
    model = CodeRule

    def list(self, request):
        code_rules = CodeRule.objects.all()
        serializer = CodeRuleSerializer(code_rules, many=True)
        return Response(
            {
                "status": True,
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    def retrieve(self, request, pk= None):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        code_rule, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = CodeRuleSerializer(code_rule)
        return Response(
            {
                "status": True,
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    @extend_schema(**create_code_rule_document)
    def create(self, request):
        serializer = CreateCodeRuleSerializer(data=request.data)
        if serializer.is_valid():
            code_rule = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Code rule created successfully!",
                    "data": CodeRuleSerializer(code_rule).data
                },
                status=status.HTTP_201_CREATED
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**update_code_rule_document)
    def update(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        code_rule, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateCodeRuleSerializer(code_rule, data=request.data, partial=True)
        if serializer.is_valid():
            code_rule = serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Code rule updated successfully!",
                    "data": CodeRuleSerializer(code_rule).data
                },
                status=status.HTTP_200_OK
            )
        return global_response_errors(serializer.errors)

    @extend_schema(**delete_code_rule_document)
    def destroy(self, request, pk):
        pk, error_response = self.get_id(pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        code_rule, error_response = self.get_object(pk=pk)
        if error_response:
            return Response(error_response, status=status.HTTP_404_NOT_FOUND)

        code_rule.delete()
        return Response(
            {
                "status": True,
                "message": "Code rule deleted successfully!"
            },
            status=status.HTTP_200_OK
        )