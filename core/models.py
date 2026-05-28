import uuid
from django.contrib.auth.models import AbstractBaseUser
from django.core.validators import FileExtensionValidator
from django.db import models
from django_extensions.db.models import TimeStampedModel
from django_softdelete.models import SoftDeleteModel
from .managers import DeletedUserManager, GlobalUserManager, SoftDeleteUserManager
from django.contrib.contenttypes.fields import GenericForeignKey, GenericRelation
from django.contrib.contenttypes.models import ContentType
from core.constant import USER_DEFAULT_SYSTEM, NotificationTypeEnum
from django.db import transaction


def generate_code_for_model(model_class):
    content_type = ContentType.objects.get_for_model(model_class)

    with transaction.atomic():
        rule = (
            CodeRule.objects
            .select_for_update()
            .get(
                content_type=content_type,
                is_active=True,
                deleted_at__isnull=True,
            )
        )

        if rule.current_number == 0:
            next_number = rule.start_number
        else:
            next_number = rule.current_number + rule.step

        rule.current_number = next_number
        rule.save(update_fields=["current_number"])

        padding_char = rule.padding_char or "0"

        number_text = str(next_number).rjust(
            rule.padding_length,
            padding_char,
        )

        prefix = rule.prefix or ""
        suffix = rule.suffix or ""

        return f"{prefix}{number_text}{suffix}"

class Role(TimeStampedModel, SoftDeleteModel):
    name = models.CharField(max_length=255, unique=True, null = True)
    code = models.CharField(max_length=100, unique=True, null = True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "roles"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)
    
class CodeRule(TimeStampedModel, SoftDeleteModel):
    content_type = models.OneToOneField(
        ContentType,
        on_delete=models.CASCADE,
        related_name="code_rules",
    )

    prefix = models.CharField(max_length=50, blank=True, null=True)
    suffix = models.CharField(max_length=50, blank=True, null=True)

    padding_length = models.PositiveSmallIntegerField(default=3)
    padding_char = models.CharField(max_length=1, default="0", null = True, blank=True)

    current_number = models.PositiveBigIntegerField(default=0)
    start_number = models.PositiveBigIntegerField(default=1)
    step = models.PositiveSmallIntegerField(default=1)

    current_period = models.CharField(max_length=20, blank=True, null=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "code_rules"
        

    def __str__(self):
        return f"{self.name} - {self.prefix}"

class User(AbstractBaseUser, TimeStampedModel, SoftDeleteModel):
    username = models.CharField(unique=True, null=True, max_length=255)
    is_active = models.BooleanField(default=True)
    role = models.ForeignKey(Role, null=True, blank=True, on_delete=models.SET_NULL)
    avatar = models.ImageField(
        upload_to="avatar/",
        blank=True,
        default=None,
        null=True,
        validators=[
            FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])
        ],
        max_length=255,
    )
    status = models.BooleanField(default=True)

    objects = SoftDeleteUserManager()
    global_objects = GlobalUserManager()
    deleted_objects = DeletedUserManager()

    USERNAME_FIELD = "username"

    token_version = models.UUIDField(default=uuid.uuid4)

    class Meta:
        db_table = "users"

    def __str__(self):
        return f"{self.pk} {self.username}"

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()

    def set_new_token_version(self):
        """
        Set a new token version (UUID) for the User.
        """
        self.token_version = uuid.uuid4()
        self.save()

    def get_new_token_version(self) -> str:
        """
        Get a new token version (UUID) for the User.
        """
        return str(self.token_version)

    def is_token_version_valid(self, token_version: str) -> bool:
        return bool(self.get_new_token_version() == token_version)

class OrganizationUnitType(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    level = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "organization_unit_types"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)

class OrganizationUnit(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE)
    organization_unit_type = models.ForeignKey(OrganizationUnitType, null=True, blank=True, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "organization_units"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)

class Gender(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "genders"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class MaritalStatus(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "marital_statuses"

    def __str__(self):
        return f"{self.code} {self.name}"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class EmployeeStatus(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "employee_statuses"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class Nationality(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "nationalities"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class Ethnicity(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "ethinicities"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class AssignmentType(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "assignment_types"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class EducationLevel(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "education_levels"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class InsuranceStatus(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "insurance_statuses"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class ContractType(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "contract_types"

    def __str__(self):
        return f"{self.code} {self.name}"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class ContractStatus(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "contract_statuses"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class Currency(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    symbol = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "currencies"

    def __str__(self):
        return f"{self.code} {self.name}"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class SalaryComponent(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "salary_components"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class JobRole(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "job_roles"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)

class EmploymentType(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "employment_types"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class JobTitle(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "job_titles"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)


class EmployeeWorkAssignmentStatus(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "employee_work_assignment_statuses"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)
    
class DocumentType(models.Model):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "document_types"

    def __str__(self):
        return f"{self.code} {self.name}"
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)
    
class WorkShift(TimeStampedModel, SoftDeleteModel):
    code = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    break_start_time = models.TimeField(null=True, blank=True)
    break_end_time = models.TimeField(null=True, blank=True)
    working_hours = models.FloatField(null=True, blank=True)
    description = models.TextField(blank=True, null=True)
    is_overnight = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "work_shifts"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_code_for_model(self.__class__)

        super().save(*args, **kwargs)

class Employee(TimeStampedModel, SoftDeleteModel):
    employee_code = models.CharField(max_length=100, unique=True, null = True)
    full_name = models.CharField(max_length=500, null = True)
    date_of_birth = models.DateField(null=True, blank=True)
    place_of_birth = models.CharField(max_length=255, null=True, blank=True)
    gender = models.ForeignKey(Gender, null=True, blank=True, on_delete=models.CASCADE)
    marital_status = models.ForeignKey(MaritalStatus, null=True, blank=True, on_delete=models.CASCADE)
    nationality = models.ForeignKey(Nationality, null=True, blank=True, on_delete=models.CASCADE)
    ethnicity = models.ForeignKey(Ethnicity, null=True, blank=True, on_delete=models.CASCADE)
    employee_status = models.ForeignKey(EmployeeStatus, null=True, blank=True, on_delete=models.CASCADE)
    avatar= models.ImageField(
        upload_to="employee_avatar/",
        blank=True,
        default=None,
        null=True,
        validators=[
            FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "webp"])
        ],
    )
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = "employees"

    def __str__(self):
        return self.full_name

class EmployeeContact(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="contacts")
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True)
    personal_email = models.EmailField(max_length=255, null=True, blank=True)
    permanent_address = models.CharField(max_length=255, null=True, blank=True)
    current_address = models.CharField(max_length=255, null=True, blank=True)
    emergency_contact_name = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    class Meta:
        db_table = "employee_contacts"

class EmployeeIdentity(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="identities")
    identity_type = models.CharField(max_length=255, null=True, blank=True)
    identity_no = models.CharField(max_length=255, null=True, blank=True)
    issue_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    place_of_issue = models.CharField(max_length=255, null=True, blank=True)
    tax_code = models.CharField(max_length=255, null=True, blank=True)
    social_insurance_no = models.CharField(max_length=255, null=True, blank=True)
    insurance_status = models.ForeignKey(InsuranceStatus, null=True, blank=True, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = "employee_identities"

class EmployeeBankAccount(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="bank_accounts")
    bank_name = models.CharField(max_length=255, null=True, blank=True)
    bank_account_no = models.CharField(max_length=255, null=True, blank=True)
    bank_account_name = models.CharField(max_length=255, null=True, blank=True)
    is_primary = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    class Meta:
        db_table = "employee_bank_accounts"

class EmployeeWorkAssignment(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="work_assignments")
    job_title = models.ForeignKey(JobTitle, null=True, blank=True, on_delete=models.CASCADE)
    job_role = models.ForeignKey(JobRole, null=True, blank=True, on_delete=models.CASCADE)
    organization_unit = models.ForeignKey(OrganizationUnit, null=True,on_delete=models.CASCADE, related_name="work_assignments")
    employment_type = models.ForeignKey(EmploymentType, null=True, blank=True, on_delete=models.CASCADE)
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    status = models.ForeignKey(EmployeeWorkAssignmentStatus, null=True, blank=True, on_delete=models.CASCADE)
    is_primary = models.BooleanField(default=False)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_work_assignments"

class EmployeeShiftAssignment(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="shift_assignments")
    work_shift = models.ForeignKey(WorkShift, null=True, blank=True, on_delete=models.CASCADE)
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True, null=True)
    assignment_type = models.ForeignKey(AssignmentType, null=True, blank=True, on_delete=models.CASCADE)
    reason = models.TextField(blank=True, null=True)
    is_current = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_shift_assignments"

class EmployeeEducation(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="educations")
    education_level = models.ForeignKey(EducationLevel, null=True, blank=True, on_delete=models.CASCADE)
    school_name = models.CharField(max_length=255, null=True, blank=True)
    major = models.CharField(max_length=255, null=True, blank=True)
    graduation_year = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_educations"

class EmployeeExperience(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="experiences")
    company_name = models.CharField(max_length=255, null=True, blank=True)
    position = models.CharField(max_length=255, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    reason = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_experiences"

class EmployeeCertificate(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="certificates")
    certificate_name = models.CharField(max_length=255, null=True, blank=True)
    issue_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    issuing_organization = models.CharField(max_length=255, null=True, blank=True)
    note = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_certificates"

class EmployeeContract(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="contracts")
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE)
    contract_code = models.CharField(max_length=255, null=True, blank=True)
    contract_type = models.ForeignKey(ContractType, null=True, blank=True, on_delete=models.CASCADE)
    contract_status = models.ForeignKey(ContractStatus, null=True, blank=True, on_delete=models.CASCADE)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    signed_date = models.DateField(null=True, blank=True)
    job_role = models.ForeignKey(JobRole, null=True, blank=True, on_delete=models.CASCADE)
    job_title = models.ForeignKey(JobTitle, null=True, blank=True, on_delete=models.CASCADE)
    organization_unit = models.ForeignKey(OrganizationUnit, null=True, blank=True, on_delete=models.CASCADE)
    file_path = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_contracts"

class EmployeeSalary(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="salaries")
    currency = models.ForeignKey(Currency, null=True, blank=True, on_delete=models.CASCADE)
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_salaries"

class EmployeeSalaryComponent(TimeStampedModel, SoftDeleteModel):
    employee_salary = models.ForeignKey(EmployeeSalary, on_delete=models.CASCADE, related_name="salary_components")
    salary_component = models.ForeignKey(SalaryComponent, null=True, blank=True, on_delete=models.CASCADE)
    amount = models.FloatField(null=True, blank=True)
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_salary_components"

class EmployeeDocument(TimeStampedModel, SoftDeleteModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="documents")
    document_type = models.ForeignKey(DocumentType, null=True, blank=True, on_delete=models.CASCADE)
    document_name = models.CharField(max_length=255, null=True, blank=True)
    issue_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    file_path = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_documents"

class EmployeeCustomField(TimeStampedModel, SoftDeleteModel):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null = True)
    field_name = models.CharField(max_length=255, null=True, blank=True)
    label = models.CharField(max_length=255, null=True, blank=True)
    field_type = models.CharField(max_length=255, null=True, blank=True)
    is_required = models.BooleanField(default=False, null=True)
    validation_rule = models.TextField(blank=True, null=True)
    display_order = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_custom_fields"

class EmployeeCustomValue(TimeStampedModel, SoftDeleteModel):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null = True)
    object_id = models.PositiveIntegerField(null = True)
    entity = GenericForeignKey('content_type', 'object_id')
    
    custom_field = models.ForeignKey(EmployeeCustomField, on_delete=models.CASCADE)
    value_text = models.TextField(null=True, blank=True)
    value_number = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    value_date = models.DateField(null=True, blank=True)
    value_boolean = models.BooleanField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employee_custom_values"
        