from drf_spectacular.utils import OpenApiParameter, OpenApiResponse
from rest_framework.exceptions import NotFound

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

from core.serializers.custom_field_serializers import (
    EmployeeCustomFieldSerializer,
    CreateEmployeeCustomFieldSerializer,
    UpdateEmployeeCustomFieldSerializer,
)

from core.serializers.code_rule_serializers import (
    CodeRuleSerializer,
    CreateCodeRuleSerializer,
    UpdateCodeRuleSerializer
)

list_employment_type_document = {
    "summary": "Get list of employment type",
    "description": "Get list of employment type.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EmploymentTypeSerializer(many=True)},
}

create_employment_type_document = {
    "summary": "Create employment type",
    "description": "Create a new employment type.",
    "request": CreateEmploymentTypeSerializer,
    "responses": {
        201: EmploymentTypeSerializer,
        400: {"message": "Validation error"},
    },
}

update_employment_type_document = {
    "summary": "Update employment type",
    "description": "Update employment type by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employment type",
        ),
    ],
    "request": UpdateEmploymentTypeSerializer,
    "responses": {
        200: EmploymentTypeSerializer,
        400: {"message": "Validation error"},
        404: {"message": "employment type does not exist!"},
    },
}

retrieve_employment_type_document = {
    "summary": "Get employment type detail",
    "description": "Get employment type detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employment type",
        ),
    ],
    "responses": {
        200: EmploymentTypeSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "employment type does not exist!"},
    },
}

delete_employment_type_document = {
    "summary": "Delete employment type",
    "description": "Delete employment type by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employment type",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "employment type deleted successfully!"},
        404: {"message": "employment type does not exist!"},
    },
}

list_employee_work_assignment_status_document = {
    "summary": "Get list of employee work assignment status",
    "description": "Get list of employee work assignment status.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EmployeeWorkAssignmentStatusSerializer(many=True)},
}

create_employee_work_assignment_status_document = {
    "summary": "Create employee work assignment status",
    "description": "Create a new employee work assignment status.",
    "request": CreateEmployeeWorkAssignmentStatusSerializer,
    "responses": {
        201: EmployeeWorkAssignmentStatusSerializer,
        400: {"message": "Validation error"},
    },
}

update_employee_work_assignment_status_document = {
    "summary": "Update employee work assignment status",
    "description": "Update employee work assignment status by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee work assignment status",
        ),
    ],
    "request": UpdateEmployeeWorkAssignmentStatusSerializer,
    "responses": {
        200: EmployeeWorkAssignmentStatusSerializer,
        400: {"message": "Validation error"},
        404: {"message": "employee work assignment status does not exist!"},
    },
}

retrieve_employee_work_assignment_status_document = {
    "summary": "Get employee work assignment status detail",
    "description": "Get employee work assignment status detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee work assignment status",
        ),
    ],
    "responses": {
        200: EmployeeWorkAssignmentStatusSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "employee work assignment status does not exist!"},
    },
}

delete_employee_work_assignment_status_document = {
    "summary": "Delete employee work assignment status",
    "description": "Delete employee work assignment status by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee work assignment status",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "employee work assignment status deleted successfully!"},
        404: {"message": "employee work assignment status does not exist!"},
    },
}

list_job_role_document = {
    "summary": "Get list of job role",
    "description": "Get list of job role.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: JobRoleSerializer(many=True)},
}

create_job_role_document = {
    "summary": "Create job role",
    "description": "Create a new job role.",
    "request": CreateJobRoleSerializer,
    "responses": {
        201: JobRoleSerializer,
        400: {"message": "Validation error"},
    },
}

update_job_role_document = {
    "summary": "Update job role",
    "description": "Update job role by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job role",
        ),
    ],
    "request": UpdateJobRoleSerializer,
    "responses": {
        200: JobRoleSerializer,
        400: {"message": "Validation error"},
        404: {"message": "job role does not exist!"},
    },
}

retrieve_job_role_document = {
    "summary": "Get job role detail",
    "description": "Get job role detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job role",
        ),
    ],
    "responses": {
        200: JobRoleSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "job role does not exist!"},
    },
}

delete_job_role_document = {
    "summary": "Delete job role",
    "description": "Delete job role by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job role",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "job role deleted successfully!"},
        404: {"message": "job role does not exist!"},
    },
}

list_job_title_document = {
    "summary": "Get list of job title",
    "description": "Get list of job title.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: JobTitleSerializer(many=True)},
}

create_job_title_document = {
    "summary": "Create job title",
    "description": "Create a new job title.",
    "request": CreateJobTitleSerializer,
    "responses": {
        201: JobTitleSerializer,
        400: {"message": "Validation error"},
    },
}

update_job_title_document = {
    "summary": "Update job title",
    "description": "Update job title by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job title",
        ),
    ],
    "request": UpdateJobTitleSerializer,
    "responses": {
        200: JobTitleSerializer,
        400: {"message": "Validation error"},
        404: {"message": "job title does not exist!"},
    },
}

retrieve_job_title_document = {
    "summary": "Get job title detail",
    "description": "Get job title detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job title",
        ),
    ],
    "responses": {
        200: JobTitleSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "job title does not exist!"},
    },
}

delete_job_title_document = {
    "summary": "Delete job title",
    "description": "Delete job title by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the job title",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "job title deleted successfully!"},
        404: {"message": "job title does not exist!"},
    },
}

list_organization_unit_type_document = {
    "summary": "Get list of organization unit type",
    "description": "Get list of organization unit type.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: OrganizationUnitTypeSerializer(many=True)},
}

create_organization_unit_type_document = {
    "summary": "Create organization unit type",
    "description": "Create a new organization unit type.",
    "request": CreateOrganizationUnitTypeSerializer,
    "responses": {
        201: OrganizationUnitTypeSerializer,
        400: {"message": "Validation error"},
    },
}

update_organization_unit_type_document = {
    "summary": "Update organization unit type",
    "description": "Update organization unit type by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the organization unit type",
        ),
    ],
    "request": UpdateOrganizationUnitTypeSerializer,
    "responses": {
        200: OrganizationUnitTypeSerializer,
        400: {"message": "Validation error"},
        404: {"message": "organization unit type does not exist!"},
    },
}

retrieve_organization_unit_type_document = {
    "summary": "Get organization unit type detail",
    "description": "Get organization unit type detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the organization unit type",
        ),
    ],
    "responses": {
        200: OrganizationUnitTypeSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "organization unit type does not exist!"},
    },
}

delete_organization_unit_type_document = {
    "summary": "Delete organization unit type",
    "description": "Delete organization unit type by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the organization unit type",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "organization unit type deleted successfully!"},
        404: {"message": "organization unit type does not exist!"},
    },
}

list_employee_status_document = {
    "summary": "Get list of employee status",
    "description": "Get list of employee status.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EmployeeStatusSerializer(many=True)},
}

create_employee_status_document = {
    "summary": "Create employee status",
    "description": "Create a new employee status.",
    "request": CreateEmployeeStatusSerializer,
    "responses": {
        201: EmployeeStatusSerializer,
        400: {"message": "Validation error"},
    },
}

update_employee_status_document = {
    "summary": "Update employee status",
    "description": "Update employee status by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee status",
        ),
    ],
    "request": UpdateEmployeeStatusSerializer,
    "responses": {
        200: EmployeeStatusSerializer,
        400: {"message": "Validation error"},
        404: {"message": "employee status does not exist!"},
    },
}

retrieve_employee_status_document = {
    "summary": "Get employee status detail",
    "description": "Get employee status detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee status",
        ),
    ],
    "responses": {
        200: EmployeeStatusSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "employee status does not exist!"},
    },
}

delete_employee_status_document = {
    "summary": "Delete employee status",
    "description": "Delete employee status by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee status",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "employee status deleted successfully!"},
        404: {"message": "employee status does not exist!"},
    },
}

list_gender_document = {
    "summary": "Get list of gender",
    "description": "Get list of gender.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: GenderSerializer(many=True)},
}

create_gender_document = {
    "summary": "Create gender",
    "description": "Create a new gender.",
    "request": CreateGenderSerializer,
    "responses": {
        201: GenderSerializer,
        400: {"message": "Validation error"},
    },
}

update_gender_document = {
    "summary": "Update gender",
    "description": "Update gender by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the gender",
        ),
    ],
    "request": UpdateGenderSerializer,
    "responses": {
        200: GenderSerializer,
        400: {"message": "Validation error"},
        404: {"message": "gender does not exist!"},
    },
}

retrieve_gender_document = {
    "summary": "Get gender detail",
    "description": "Get gender detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the gender",
        ),
    ],
    "responses": {
        200: GenderSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "gender does not exist!"},
    },
}

delete_gender_document = {
    "summary": "Delete gender",
    "description": "Delete gender by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the gender",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "gender deleted successfully!"},
        404: {"message": "gender does not exist!"},
    },
}

list_marital_status_document = {
    "summary": "Get list of marital status",
    "description": "Get list of marital status.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: MaritalStatusSerializer(many=True)},
}

create_marital_status_document = {
    "summary": "Create marital status",
    "description": "Create a new marital status.",
    "request": CreateMaritalStatusSerializer,
    "responses": {
        201: MaritalStatusSerializer,
        400: {"message": "Validation error"},
    },
}

update_marital_status_document = {
    "summary": "Update marital status",
    "description": "Update marital status by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the marital status",
        ),
    ],
    "request": UpdateMaritalStatusSerializer,
    "responses": {
        200: MaritalStatusSerializer,
        400: {"message": "Validation error"},
        404: {"message": "marital status does not exist!"},
    },
}

retrieve_marital_status_document = {
    "summary": "Get marital status detail",
    "description": "Get marital status detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the marital status",
        ),
    ],
    "responses": {
        200: MaritalStatusSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "marital status does not exist!"},
    },
}

delete_marital_status_document = {
    "summary": "Delete marital status",
    "description": "Delete marital status by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the marital status",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "marital status deleted successfully!"},
        404: {"message": "marital status does not exist!"},
    },
}

list_nationality_document = {
    "summary": "Get list of nationality",
    "description": "Get list of nationality.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: NationalitySerializer(many=True)},
}

create_nationality_document = {
    "summary": "Create nationality",
    "description": "Create a new nationality.",
    "request": CreateNationalitySerializer,
    "responses": {
        201: NationalitySerializer,
        400: {"message": "Validation error"},
    },
}

update_nationality_document = {
    "summary": "Update nationality",
    "description": "Update nationality by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the nationality",
        ),
    ],
    "request": UpdateNationalitySerializer,
    "responses": {
        200: NationalitySerializer,
        400: {"message": "Validation error"},
        404: {"message": "nationality does not exist!"},
    },
}

retrieve_nationality_document = {
    "summary": "Get nationality detail",
    "description": "Get nationality detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the nationality",
        ),
    ],
    "responses": {
        200: NationalitySerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "nationality does not exist!"},
    },
}

delete_nationality_document = {
    "summary": "Delete nationality",
    "description": "Delete nationality by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the nationality",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "nationality deleted successfully!"},
        404: {"message": "nationality does not exist!"},
    },
}

list_ethnicity_document = {
    "summary": "Get list of ethnicity",
    "description": "Get list of ethnicity.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EthnicitySerializer(many=True)},
}

create_ethnicity_document = {
    "summary": "Create ethnicity",
    "description": "Create a new ethnicity.",
    "request": CreateEthnicitySerializer,
    "responses": {
        201: EthnicitySerializer,
        400: {"message": "Validation error"},
    },
}

update_ethnicity_document = {
    "summary": "Update ethnicity",
    "description": "Update ethnicity by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the ethnicity",
        ),
    ],
    "request": UpdateEthnicitySerializer,
    "responses": {
        200: EthnicitySerializer,
        400: {"message": "Validation error"},
        404: {"message": "ethnicity does not exist!"},
    },
}

retrieve_ethnicity_document = {
    "summary": "Get ethnicity detail",
    "description": "Get ethnicity detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the ethnicity",
        ),
    ],
    "responses": {
        200: EthnicitySerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "ethnicity does not exist!"},
    },
}

delete_ethnicity_document = {
    "summary": "Delete ethnicity",
    "description": "Delete ethnicity by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the ethnicity",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "ethnicity deleted successfully!"},
        404: {"message": "ethnicity does not exist!"},
    },
}

list_assignment_type_document = {
    "summary": "Get list of assignment type",
    "description": "Get list of assignment type.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: AssignmentTypeSerializer(many=True)},
}

create_assignment_type_document = {
    "summary": "Create assignment type",
    "description": "Create a new assignment type.",
    "request": CreateAssignmentTypeSerializer,
    "responses": {
        201: AssignmentTypeSerializer,
        400: {"message": "Validation error"},
    },
}

update_assignment_type_document = {
    "summary": "Update assignment type",
    "description": "Update assignment type by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the assignment type",
        ),
    ],
    "request": UpdateAssignmentTypeSerializer,
    "responses": {
        200: AssignmentTypeSerializer,
        400: {"message": "Validation error"},
        404: {"message": "assignment type does not exist!"},
    },
}

retrieve_assignment_type_document = {
    "summary": "Get assignment type detail",
    "description": "Get assignment type detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the assignment type",
        ),
    ],
    "responses": {
        200: AssignmentTypeSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "assignment type does not exist!"},
    },
}

delete_assignment_type_document = {
    "summary": "Delete assignment type",
    "description": "Delete assignment type by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the assignment type",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "assignment type deleted successfully!"},
        404: {"message": "assignment type does not exist!"},
    },
}

list_education_level_document = {
    "summary": "Get list of education level",
    "description": "Get list of education level.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EducationLevelSerializer(many=True)},
}

create_education_level_document = {
    "summary": "Create education level",
    "description": "Create a new education level.",
    "request": CreateEducationLevelSerializer,
    "responses": {
        201: EducationLevelSerializer,
        400: {"message": "Validation error"},
    },
}

update_education_level_document = {
    "summary": "Update education level",
    "description": "Update education level by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the education level",
        ),
    ],
    "request": UpdateEducationLevelSerializer,
    "responses": {
        200: EducationLevelSerializer,
        400: {"message": "Validation error"},
        404: {"message": "education level does not exist!"},
    },
}

retrieve_education_level_document = {
    "summary": "Get education level detail",
    "description": "Get education level detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the education level",
        ),
    ],
    "responses": {
        200: EducationLevelSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "education level does not exist!"},
    },
}

delete_education_level_document = {
    "summary": "Delete education level",
    "description": "Delete education level by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the education level",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "education level deleted successfully!"},
        404: {"message": "education level does not exist!"},
    },
}

list_insurance_status_document = {
    "summary": "Get list of insurance status",
    "description": "Get list of insurance status.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: InsuranceStatusSerializer(many=True)},
}

create_insurance_status_document = {
    "summary": "Create insurance status",
    "description": "Create a new insurance status.",
    "request": CreateInsuranceStatusSerializer,
    "responses": {
        201: InsuranceStatusSerializer,
        400: {"message": "Validation error"},
    },
}

update_insurance_status_document = {
    "summary": "Update insurance status",
    "description": "Update insurance status by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the insurance status",
        ),
    ],
    "request": UpdateInsuranceStatusSerializer,
    "responses": {
        200: InsuranceStatusSerializer,
        400: {"message": "Validation error"},
        404: {"message": "insurance status does not exist!"},
    },
}

retrieve_insurance_status_document = {
    "summary": "Get insurance status detail",
    "description": "Get insurance status detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the insurance status",
        ),
    ],
    "responses": {
        200: InsuranceStatusSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "insurance status does not exist!"},
    },
}

delete_insurance_status_document = {
    "summary": "Delete insurance status",
    "description": "Delete insurance status by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the insurance status",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "insurance status deleted successfully!"},
        404: {"message": "insurance status does not exist!"},
    },
}

list_contract_status_document = {
    "summary": "Get list of contract status",
    "description": "Get list of contract status.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: ContractStatusSerializer(many=True)},
}

create_contract_status_document = {
    "summary": "Create contract status",
    "description": "Create a new contract status.",
    "request": CreateContractStatusSerializer,
    "responses": {
        201: ContractStatusSerializer,
        400: {"message": "Validation error"},
    },
}

update_contract_status_document = {
    "summary": "Update contract status",
    "description": "Update contract status by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract status",
        ),
    ],
    "request": UpdateContractStatusSerializer,
    "responses": {
        200: ContractStatusSerializer,
        400: {"message": "Validation error"},
        404: {"message": "contract status does not exist!"},
    },
}

retrieve_contract_status_document = {
    "summary": "Get contract status detail",
    "description": "Get contract status detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract status",
        ),
    ],
    "responses": {
        200: ContractStatusSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "contract status does not exist!"},
    },
}

delete_contract_status_document = {
    "summary": "Delete contract status",
    "description": "Delete contract status by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract status",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "contract status deleted successfully!"},
        404: {"message": "contract status does not exist!"},
    },
}

list_currency_document = {
    "summary": "Get list of currency",
    "description": "Get list of currency.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: CurrencySerializer(many=True)},
}

create_currency_document = {
    "summary": "Create currency",
    "description": "Create a new currency.",
    "request": CreateCurrencySerializer,
    "responses": {
        201: CurrencySerializer,
        400: {"message": "Validation error"},
    },
}

update_currency_document = {
    "summary": "Update currency",
    "description": "Update currency by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the currency",
        ),
    ],
    "request": UpdateCurrencySerializer,
    "responses": {
        200: CurrencySerializer,
        400: {"message": "Validation error"},
        404: {"message": "currency does not exist!"},
    },
}

retrieve_currency_document = {
    "summary": "Get currency detail",
    "description": "Get currency detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the currency",
        ),
    ],
    "responses": {
        200: CurrencySerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "currency does not exist!"},
    },
}

delete_currency_document = {
    "summary": "Delete currency",
    "description": "Delete currency by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the currency",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "currency deleted successfully!"},
        404: {"message": "currency does not exist!"},
    },
}

list_salary_component_document = {
    "summary": "Get list of salary component",
    "description": "Get list of salary component.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: SalaryComponentSerializer(many=True)},
}

create_salary_component_document = {
    "summary": "Create salary component",
    "description": "Create a new salary component.",
    "request": CreateSalaryComponentSerializer,
    "responses": {
        201: SalaryComponentSerializer,
        400: {"message": "Validation error"},
    },
}

update_salary_component_document = {
    "summary": "Update salary component",
    "description": "Update salary component by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the salary component",
        ),
    ],
    "request": UpdateSalaryComponentSerializer,
    "responses": {
        200: SalaryComponentSerializer,
        400: {"message": "Validation error"},
        404: {"message": "salary component does not exist!"},
    },
}

retrieve_salary_component_document = {
    "summary": "Get salary component detail",
    "description": "Get salary component detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the salary component",
        ),
    ],
    "responses": {
        200: SalaryComponentSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "salary component does not exist!"},
    },
}

delete_salary_component_document = {
    "summary": "Delete salary component",
    "description": "Delete salary component by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the salary component",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "salary component deleted successfully!"},
        404: {"message": "salary component does not exist!"},
    },
}

list_contract_type_document = {
    "summary": "Get list of contract type",
    "description": "Get list of contract type.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: ContractTypeSerializer(many=True)},
}
create_contract_type_document = {
    "summary": "Create contract type",
    "description": "Create a new contract type.",
    "request": CreateContractTypeSerializer,
    "responses": {
        201: ContractTypeSerializer,
        400: {"message": "Validation error"},
    },
}
update_contract_type_document = {
    "summary": "Update contract type",
    "description": "Update contract type by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract type",
        ),
    ],
    "request": UpdateContractTypeSerializer,
    "responses": {
        200: ContractTypeSerializer,
        400: {"message": "Validation error"},
        404: {"message": "contract type does not exist!"},
    },
}
retrieve_contract_type_document = {
    "summary": "Get contract type detail",
    "description": "Get contract type detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract type",
        ),
    ],
    "responses": {
        200: ContractTypeSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "contract type does not exist!"},
    },
}
delete_contract_type_document = {
    "summary": "Delete contract type",
    "description": "Delete contract type by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the contract type",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "contract type deleted successfully!"},
        404: {"message": "contract type does not exist!"},
    },
}

list_custom_field_document = {
    "summary": "Get list of custom fields",
    "description": "Get list of custom fields.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: EmployeeCustomFieldSerializer(many=True)},
}

create_custom_field_document = {
    "summary": "Create custom field",
    "description": "Create a new custom field.",
    "request": CreateEmployeeCustomFieldSerializer,
    "responses": {
        201: EmployeeCustomFieldSerializer,
        400: {"message": "Validation error"},
    },
}

update_custom_field_document = {
    "summary": "Update custom field",
    "description": "Update custom field by id (partial update supported).",
    "request": UpdateEmployeeCustomFieldSerializer,
    "responses": {
        200: EmployeeCustomFieldSerializer,
        400: {"message": "Validation error"},
        404: {"message": "custom field does not exist!"},
    },
}

list_code_rule_document = {
    "summary": "Get list of code rules",
    "description": "Get list of code rules.",
    "parameters": [
        OpenApiParameter("page", int, required=False, default=1, description="Page number"),
        OpenApiParameter(
            "page_size",
            int,
            required=False,
            default=10,
            description="Number of items per page",
        ),
        OpenApiParameter(
            "q",
            str,
            required=False,
            description="Search",
        ),
    ],
    "responses": {200: CodeRuleSerializer(many=True)},
}
create_code_rule_document = {
    "summary": "Create code rule",
    "description": "Create a new code rule.",
    "request": CreateCodeRuleSerializer,
    "responses": {
        201: CodeRuleSerializer,
        400: {"message": "Validation error"},
    },
}
update_code_rule_document = {
    "summary": "Update code rule",
    "description": "Update code rule by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the code rule",
        ),
    ],
    "request": UpdateCodeRuleSerializer,
    "responses": {
        200: CodeRuleSerializer,
        400: {"message": "Validation error"},
        404: {"message": "Code rule does not exist!"},
    },
}
retrieve_code_rule_document = {
    "summary": "Get code rule detail",
    "description": "Get code rule detail by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the code rule",
        ),
    ],
    "responses": {
        200: CodeRuleSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "Code rule does not exist!"},
    },
}
delete_code_rule_document = {
    "summary": "Delete code rule",
    "description": "Delete code rule by id.",
    "parameters": [
        OpenApiParameter(
            "id",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the code rule",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "code rule deleted successfully!"},
        404: {"message": "Code rule does not exist!"},
    },
}