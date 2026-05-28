from drf_spectacular.utils import OpenApiParameter

from core.serializers.organization_serializers import (
    OrganizationUnitSerializer,
    CreateOrganizationUnitSerializer,
    UpdateOrganizationUnitSerializer,
)

list_organization_unit_document = {
    "summary": "Get list of organization units",
    "description": "Retrieve all active organization units.",
    "responses": {200: OrganizationUnitSerializer(many=True)},
}

retrieve_organization_unit_document = {
    "summary": "Get organization unit detail",
    "description": "Retrieve organization unit detail by id.",
    "responses": {
        200: OrganizationUnitSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "OrganizationUnit with ID {pk} does not exist!"},
    },
}

create_organization_unit_document = {
    "summary": "Create organization unit",
    "description": "Create a new organization unit.",
    "request": CreateOrganizationUnitSerializer,
    "responses": {
        201: OrganizationUnitSerializer,
        400: {"message": "Validation error"},
    },
}

update_organization_unit_document = {
    "summary": "Update organization unit",
    "description": "Update organization unit by id (partial update supported).",
    "request": UpdateOrganizationUnitSerializer,
    "responses": {
        200: OrganizationUnitSerializer,
        400: {"message": "Validation error"},
        404: {"message": "OrganizationUnit with ID {pk} does not exist!"},
    },
}

delete_organization_unit_document = {
    "summary": "Delete organization unit",
    "description": "Delete organization unit by id.",
    "responses": {
        200: {"status": True, "message": "OrganizationUnit with ID {pk} has been deleted successfully!"},
        404: {"message": "OrganizationUnit with ID {pk} does not exist!"},
    },
}

# Work shift documents
from core.serializers.work_shift_serializers import (
    WorkShiftSerializer,
    CreateWorkShiftSerializer,
    UpdateWorkShiftSerializer,
)

list_work_shift_document = {
    "summary": "Get list of work shifts",
    "description": "Retrieve all active work shifts.",
    "responses": {200: WorkShiftSerializer(many=True)},
}

retrieve_work_shift_document = {
    "summary": "Get work shift detail",
    "description": "Retrieve work shift detail by id.",
    "responses": {
        200: WorkShiftSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "WorkShift with ID {pk} does not exist!"},
    },
}

create_work_shift_document = {
    "summary": "Create work shift",
    "description": "Create a new work shift.",
    "request": CreateWorkShiftSerializer,
    "responses": {
        201: WorkShiftSerializer,
        400: {"message": "Validation error"},
    },
}

update_work_shift_document = {
    "summary": "Update work shift",
    "description": "Update work shift by id (partial update supported).",
    "request": UpdateWorkShiftSerializer,
    "responses": {
        200: WorkShiftSerializer,
        400: {"message": "Validation error"},
        404: {"message": "WorkShift with ID {pk} does not exist!"},
    },
}

delete_work_shift_document = {
    "summary": "Delete work shift",
    "description": "Delete work shift by id.",
    "responses": {
        200: {"status": True, "message": "WorkShift with ID {pk} has been deleted successfully!"},
        404: {"message": "WorkShift with ID {pk} does not exist!"},
    },
}

# Employee documents
from core.serializers.employee_serializers import (
    EmployeeSerializer,
    CreateEmployeeSerializer,
)

list_employee_document = {
    "summary": "Get list of employees",
    "description": "Retrieve all active employees.",
    "responses": {200: EmployeeSerializer(many=True)},
}

retrieve_employee_document = {
    "summary": "Get employee detail",
    "description": "Retrieve employee detail by id.",
    "responses": {
        200: EmployeeSerializer,
        400: {"message": "Invalid ID. ID must be an integer!"},
        404: {"message": "Employee with ID {pk} does not exist!"},
    },
}

create_employee_document = {
    "summary": "Create employee",
    "description": "Create a new employee with nested contact/identity/work assignments.",
    "request": CreateEmployeeSerializer,
    "responses": {
        201: EmployeeSerializer,
        400: {"message": "Validation error"},
    },
}

update_employee_document = {
    "summary": "Update employee",
    "description": "Update employee by id (partial update supported).",
    "parameters": [
        OpenApiParameter(
            "pk",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee",
        ),
    ],
    "request": CreateEmployeeSerializer,
    "responses": {
        200: EmployeeSerializer,
        400: {"message": "Validation error"},
        404: {"message": "Employee with ID {pk} does not exist!"},
    },
}

delete_employee_document = {
    "summary": "Delete employee",
    "description": "Soft-delete employee by id (set is_active=false).",
    "parameters": [
        OpenApiParameter(
            "pk",
            type=int,
            location=OpenApiParameter.PATH,
            description="ID of the employee",
        ),
    ],
    "responses": {
        200: {"status": True, "message": "Employee with ID {pk} has been deleted successfully!"},
        404: {"message": "Employee with ID {pk} does not exist!"},
    },
}
