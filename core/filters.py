from core.models import EmploymentType, JobRole, JobTitle, EmployeeWorkAssignmentStatus,\
OrganizationUnitType, EmployeeStatus, Gender, MaritalStatus, Nationality, Ethnicity, AssignmentType,\
EducationLevel, InsuranceStatus, ContractStatus, ContractType, Currency, SalaryComponent
# pyrefly: ignore [missing-import]
from django.db.models import Q
from django_filters import rest_framework as filters

class EmploymentTypeFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )

    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )

    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )

    class Meta:
        model = EmploymentType
        fields = []

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class JobRoleFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = JobRole
        fields = []

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class JobTitleFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = JobTitle
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class EmployeeWorkAssignmentStatusFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = EmployeeWorkAssignmentStatus
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class OrganizationUnitTypeFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = OrganizationUnitType
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class EmployeeStatusFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = EmployeeStatus
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class GenderFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = Gender
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class MaritalStatusFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = MaritalStatus
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )

class NationalityFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = Nationality
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class EthnicityFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = Ethnicity
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class AssignmentTypeFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = AssignmentType
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class EducationLevelFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = EducationLevel
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class InsuranceStatusFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = InsuranceStatus
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class ContractStatusFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = ContractStatus
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class ContractTypeFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = ContractType
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class CurrencyFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = Currency
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )


class SalaryComponentFilter(filters.FilterSet):
    q = filters.CharFilter(
        method="search_filter",
        label="Search"
    )
    is_active = filters.BooleanFilter(
        field_name="is_active",
        label="Is Active"
    )
    ordering = filters.OrderingFilter(
        fields=(
            'id',
            'name',
            'created_at',
            'updated_at',
        ),
    )
    class Meta:
        model = SalaryComponent
        fields = []
    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(code__icontains=value)
        )