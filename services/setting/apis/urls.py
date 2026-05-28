from django.urls import include, path
from rest_framework import routers

from .views import (
    EmploymentTypeViewSet,
    EmployeeWorkAssignmentStatusViewSet,
    JobRoleViewSet,
    JobTitleViewSet,
    OrganizationUnitTypeViewSet,
    EmployeeStatusViewSet,
    GenderViewSet,
    MaritalStatusViewSet,
    NationalityViewSet,
    EthnicityViewSet,
    AssignmentTypeViewSet,
    EducationLevelViewSet,
    InsuranceStatusViewSet,
    ContractStatusViewSet,
    ContractTypeViewSet,
    CurrencyViewSet,
    SalaryComponentViewSet,
    CustomFieldViewSet,
    ContentTypeViewSet,
    CodeRuleViewSet,
)


router = routers.DefaultRouter()
router.register(r"v1/employment_type", EmploymentTypeViewSet, basename="employment_type")
router.register(r"v1/employee_work_assignment_status", EmployeeWorkAssignmentStatusViewSet, basename="employee_work_assignment_status")
router.register(r"v1/job_role", JobRoleViewSet, basename="job_role")
router.register(r"v1/job_title", JobTitleViewSet, basename="job_title")
router.register(r"v1/organization_unit_type", OrganizationUnitTypeViewSet, basename="organization_unit_type")
router.register(r"v1/employee_status", EmployeeStatusViewSet, basename="employee_status")
router.register(r"v1/gender", GenderViewSet, basename="gender")
router.register(r"v1/marital_status", MaritalStatusViewSet, basename="marital_status")
router.register(r"v1/nationality", NationalityViewSet, basename="nationality")
router.register(r"v1/ethnicity", EthnicityViewSet, basename="ethnicity")
router.register(r"v1/assignment_type", AssignmentTypeViewSet, basename="assignment_type")
router.register(r"v1/education_level", EducationLevelViewSet, basename="education_level")
router.register(r"v1/insurance_status", InsuranceStatusViewSet, basename="insurance_status")
router.register(r"v1/contract_status", ContractStatusViewSet, basename="contract_status")
router.register(r"v1/contract_type", ContractTypeViewSet, basename="contract_type")
router.register(r"v1/currency", CurrencyViewSet, basename="currency")
router.register(r"v1/salary_component", SalaryComponentViewSet, basename="salary_component")
router.register(r"v1/custom_field", CustomFieldViewSet, basename="custom_field")
router.register(r"v1/content_types", ContentTypeViewSet, basename="content_type")
router.register(r"v1/code_rules", CodeRuleViewSet, basename="code_rule")
urlpatterns = [
    path(r"", include(router.urls)),
]
