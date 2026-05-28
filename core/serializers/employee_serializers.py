from django.core.exceptions import ValidationError
from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType


from core.models import (
    Employee, EmployeeContact, EmployeeEducation, EmployeeIdentity, EmployeeBankAccount, EmployeeWorkAssignment, EmployeeShiftAssignment, EmployeeExperience, EmployeeCertificate, InsuranceStatus, OrganizationUnit, JobTitle, JobRole, EmploymentType, EmployeeWorkAssignmentStatus,
    WorkShift, AssignmentType, EducationLevel,
    Gender, MaritalStatus, Nationality, Ethnicity, EmployeeStatus, EmployeeCustomField, EmployeeCustomValue
)
from core.serializers.insurance_status_serializers import InsuranceStatusSerializer
from core.serializers.organization_serializers import OrganizationUnitSerializer
from core.serializers.employee_work_assignment_serializers import JobRoleSerializer, JobTitleSerializer, EmploymentTypeSerializer, EmployeeWorkAssignmentStatusSerializer

from core.serializers.work_shift_serializers import WorkShiftSerializer
from core.serializers.assignment_type_serializers import AssignmentTypeSerializer
from core.serializers.education_level_serializers import EducationLevelSerializer

from core.serializers.employee_dependence_serializers import GenderSerializer, MaritalStatusSerializer, NationalitySerializer, EthnicitySerializer, EmployeeStatusSerializer

class EmployeeCustomValueSimpleSerializer(serializers.ModelSerializer):
    value = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeCustomValue
        fields = ["value"]

    def get_value(self, obj):
        # Chọn kiểu dữ liệu hợp lý
        if obj.value_text is not None:
            return obj.value_text
        if obj.value_number is not None:
            return float(obj.value_number)
        if obj.value_date is not None:
            return obj.value_date.isoformat()
        if obj.value_boolean is not None:
            return obj.value_boolean
        return None

class EmployeeCustomValuesDictSerializer(serializers.Serializer):
    """Chuyển tất cả custom values thành dict: {field_name: value}"""
    def to_representation(self, instance):
        # instance là queryset hoặc list của EmployeeCustomValue
        result = {}
        for cv in instance:
            field_name = cv.custom_field.field_name
            # Lấy giá trị đúng kiểu
            if cv.value_text is not None:
                value = cv.value_text
            elif cv.value_number is not None:
                value = float(cv.value_number)
            elif cv.value_date is not None:
                value = cv.value_date.isoformat()
            elif cv.value_boolean is not None:
                value = cv.value_boolean
            else:
                value = None
            result[field_name] = value
        return result

class EmployeeContactSerializer(serializers.ModelSerializer):
    custom_values = serializers.SerializerMethodField()
    class Meta:
        model = EmployeeContact
        fields = ["id", "created", "modified", "phone_number", "email", "personal_email", "permanent_address", "current_address", "emergency_contact_name", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeIdentitySerializer(serializers.ModelSerializer):
    insurance_status = InsuranceStatusSerializer(read_only=True)
    custom_values = serializers.SerializerMethodField()
    class Meta:
        model = EmployeeIdentity
        fields = ["id", "created", "modified", "identity_no", "issue_date", "expiry_date", 
        "place_of_issue", "tax_code", "social_insurance_no", "insurance_status", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeBankAccountSerializer(serializers.ModelSerializer):
    custom_values = serializers.SerializerMethodField()
    class Meta:
        model = EmployeeBankAccount
        fields = ["id", "created", "modified", "bank_name", "bank_account_no", "bank_account_name", "is_primary", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeWorkAssignmentSerializer(serializers.Serializer):
    organization_unit = OrganizationUnitSerializer(read_only=True)
    job_title = JobTitleSerializer(read_only=True)
    job_role = JobRoleSerializer(read_only=True)
    employment_type = EmploymentTypeSerializer(read_only=True)
    status = EmployeeWorkAssignmentStatusSerializer(read_only=True)
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeWorkAssignment
        fields = ["id", "created", "modified", "organization_unit", "job_title", "job_role", "employment_type", "effective_from", "effective_to", "status", "is_primary",
        "description", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeShiftAssignmentSerializer(serializers.ModelSerializer):
    work_shift = WorkShiftSerializer(read_only=True)
    assignment_type = AssignmentTypeSerializer(read_only=True)
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeShiftAssignment
        fields = ["id", "created", "modified", "work_shift", "effective_from", "effective_to", "description", "assignment_type", "reason", "is_current", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeEducationSerializer(serializers.ModelSerializer):
    education_level = EducationLevelSerializer(read_only=True)
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeEducation
        fields = ["id", "created", "modified", "education_level", "school_name", "major", "graduation_year", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeExperienceSerializer(serializers.ModelSerializer):
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeExperience
        fields = ["id", "created", "modified", "company_name", "position", "start_date", "end_date", "reason", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeCertificateSerializer(serializers.ModelSerializer):
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = EmployeeCertificate
        fields = ["id", "created", "modified", "certificate_name", "issuing_organization", "issue_date", "expiry_date", "note", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class EmployeeSerializer(serializers.ModelSerializer):
    contact = EmployeeContactSerializer(source="contacts", read_only=True, many=True)
    identity = EmployeeIdentitySerializer(source="identities", read_only=True, many=True)
    bank_accounts = EmployeeBankAccountSerializer(many=True, read_only=True)
    work_assignments = EmployeeWorkAssignmentSerializer(many=True, read_only=True)
    shift_assignments = EmployeeShiftAssignmentSerializer(many=True, read_only=True)
    educations = EmployeeEducationSerializer(many=True, read_only=True)
    experiences = EmployeeExperienceSerializer(many=True, read_only=True)
    certificates = EmployeeCertificateSerializer(many=True, read_only=True)
    gender = GenderSerializer(read_only=True)
    marital_status = MaritalStatusSerializer(read_only=True)
    nationality = NationalitySerializer(read_only=True)
    ethnicity = EthnicitySerializer(read_only=True)
    employee_status = EmployeeStatusSerializer(read_only=True)
    custom_values = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ["id", "created", "modified", "full_name", "employee_code", "date_of_birth", "place_of_birth", "gender", "marital_status", "nationality", "ethnicity", "employee_status", "contact", "identity", "bank_accounts", "work_assignments", "shift_assignments", "educations", "experiences", "certificates", "custom_values", "is_active"]

    def get_custom_values(self, obj):
        values = EmployeeCustomValue.objects.filter(
            content_type=ContentType.objects.get_for_model(obj),
            object_id=obj.id,
            is_active=True
        )
        return EmployeeCustomValuesDictSerializer(values).data

class CreateEmployeeCustomValueSerializer(serializers.Serializer):
    custom_field = serializers.IntegerField(required=True)
    value_text = serializers.CharField(required=False, allow_blank=True)
    value_number = serializers.FloatField(required=False)
    value_date = serializers.DateField(required=False)
    value_boolean = serializers.BooleanField(required=False)

    def validate(self, data):
        custom_field_id = data.get("custom_field")

        try:
            custom_field = EmployeeCustomField.objects.get(id=custom_field_id)
            data["custom_field"] = custom_field
        except EmployeeCustomField.DoesNotExist:
            raise ValidationError("Custom field does not exist.")
        
        return data

class CreateEmployeeContactSerializer(serializers.Serializer):
    phone_number = serializers.CharField(required=False, allow_blank=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    personal_email = serializers.EmailField(required=False, allow_blank=True)
    permanent_address = serializers.CharField(required=False, allow_blank=True)
    current_address = serializers.CharField(required=False, allow_blank=True)
    emergency_contact_name = serializers.CharField(required=False, allow_blank=True)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

class CreateEmployeeIdentitySerializer(serializers.Serializer):
    identity_no = serializers.CharField(required=False, allow_blank=True)
    issue_date = serializers.DateField(required=False)
    expiry_date = serializers.DateField(required=False)
    place_of_issue = serializers.CharField(required=False, allow_blank=True)
    tax_code = serializers.CharField(required=False, allow_blank=True)
    social_insurance_no = serializers.CharField(required=False, allow_blank=True)
    insurance_status = serializers.IntegerField(required=False)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        issue_date = data.get("issue_date")
        expiry_date = data.get("expiry_date")
        insurance_status = data.get("insurance_status")

        if issue_date and expiry_date and issue_date > expiry_date:
            raise ValidationError("Issue date cannot be later than expiry date.")
        
        if insurance_status:
            try:
                insurance_status_obj = InsuranceStatus.objects.get(id=insurance_status)
                data["insurance_status"] = insurance_status_obj
            except InsuranceStatus.DoesNotExist:
                raise ValidationError("Insurance status does not exist.")
            
        return data
    
class CreateEmployeeBankAccountSerializer(serializers.Serializer):
    bank_name = serializers.CharField(required=False, allow_blank=True)
    bank_account_no = serializers.CharField(required=False, allow_blank=True)
    bank_account_name = serializers.CharField(required=False, allow_blank=True)
    is_primary = serializers.BooleanField(default=False)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

class CreateEmployeeWorkAssignmentStatusSerializer(serializers.Serializer):
    organization_unit = serializers.IntegerField(required=True)
    job_title = serializers.IntegerField(required=True)
    job_role = serializers.IntegerField(required=True)
    employment_type = serializers.IntegerField(required=True)
    effective_from = serializers.DateField(required=True)
    effective_to = serializers.DateField(required=False)
    description = serializers.CharField(required=False, allow_blank=True)
    status = serializers.IntegerField(required=False)
    is_primary = serializers.BooleanField(default=False)
    description = serializers.CharField(required=False, allow_blank=True)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        effective_from = data.get("effective_from")
        effective_to = data.get("effective_to")
        organization_unit_id = data.get("organization_unit")
        job_title_id = data.get("job_title")
        job_role_id = data.get("job_role")
        employment_type_id = data.get("employment_type")
        status_id = data.get("status")

        if effective_from and effective_to and effective_from > effective_to:
            raise ValidationError("Effective from date cannot be later than effective to date.")
        
        try:
            organization_unit = OrganizationUnit.objects.get(id=organization_unit_id)
            data["organization_unit"] = organization_unit
        except OrganizationUnit.DoesNotExist:
            raise ValidationError("Organization unit does not exist.")
        
        try:
            job_title = JobTitle.objects.get(id=job_title_id)
            data["job_title"] = job_title
        except JobTitle.DoesNotExist:
            raise ValidationError("Job title does not exist.")
        
        try:
            job_role = JobRole.objects.get(id=job_role_id)
            data["job_role"] = job_role
        except JobRole.DoesNotExist:
            raise ValidationError("Job role does not exist.")
        
        try:
            employment_type = EmploymentType.objects.get(id=employment_type_id)
            data["employment_type"] = employment_type
        except EmploymentType.DoesNotExist:
            raise ValidationError("Employment type does not exist.")
        
        if status_id:
            try:
                status = EmployeeWorkAssignmentStatus.objects.get(id=status_id)
                data["status"] = status
            except EmployeeWorkAssignmentStatus.DoesNotExist:
                raise ValidationError("Status does not exist.")
            
        return data
    
class CreateEmployeeShiftAssignmentSerializer(serializers.Serializer):
    work_shift = serializers.IntegerField(required=True)
    effective_from = serializers.DateField(required=True)
    effective_to = serializers.DateField(required=False)
    description = serializers.CharField(required=False, allow_blank=True)
    assignment_type = serializers.IntegerField(required=False)
    reason = serializers.CharField(required=False, allow_blank=True)
    is_current = serializers.BooleanField(default=False)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        effective_from = data.get("effective_from")
        effective_to = data.get("effective_to")
        work_shift_id = data.get("work_shift")
        assignment_type_id = data.get("assignment_type")

        if effective_from and effective_to and effective_from > effective_to:
            raise ValidationError("Effective from date cannot be later than effective to date.")
        
        try:
            work_shift = WorkShift.objects.get(id=work_shift_id)
            data["work_shift"] = work_shift
        except WorkShift.DoesNotExist:
            raise ValidationError("Work shift does not exist.")
        
        if assignment_type_id:
            try:
                assignment_type = AssignmentType.objects.get(id=assignment_type_id)
                data["assignment_type"] = assignment_type
            except AssignmentType.DoesNotExist:
                raise ValidationError("Assignment type does not exist.")
            
        return data
    
class CreateEmployeeEducationSerializer(serializers.Serializer):
    education_level = serializers.IntegerField(required=True)
    school_name = serializers.CharField(required=False, allow_blank=True)
    major = serializers.CharField(required=False, allow_blank=True)
    graduation_year = serializers.IntegerField(required=False)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        education_level_id = data.get("education_level")

        try:
            education_level = EducationLevel.objects.get(id=education_level_id)
            data["education_level"] = education_level
        except EducationLevel.DoesNotExist:
            raise ValidationError("Education level does not exist.")
        
        return data
    
class CreateEmployeeExperienceSerializer(serializers.Serializer):
    company_name = serializers.CharField(required=False, allow_blank=True)
    position = serializers.CharField(required=False, allow_blank=True)
    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)
    reason = serializers.CharField(required=False, allow_blank=True)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        start_date = data.get("start_date")
        end_date = data.get("end_date")

        if start_date and end_date and start_date > end_date:
            raise ValidationError("Start date cannot be later than end date.")
        
        return data
    
class CreateEmployeeCertificateSerializer(serializers.Serializer):
    certificate_name = serializers.CharField(required=False, allow_blank=True)
    issuing_organization = serializers.CharField(required=False, allow_blank=True)
    issue_date = serializers.DateField(required=False)
    expiry_date = serializers.DateField(required=False)
    note = serializers.CharField(required=False, allow_blank=True)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        issue_date = data.get("issue_date")
        expiry_date = data.get("expiry_date")

        if issue_date and expiry_date and issue_date > expiry_date:
            raise ValidationError("Issue date cannot be later than expiry date.")
        
        return data
    
class CreateEmployeeSerializer(serializers.Serializer):
    full_name = serializers.CharField(required=True, error_messages={"required": "Full name is required!", "blank": "Full name cannot be empty!"})
    employee_code = serializers.CharField(required=True, error_messages={"required": "Employee code is required!", "blank": "Employee code cannot be empty!"})
    date_of_birth = serializers.DateField(required=False)
    place_of_birth = serializers.CharField(required=False, allow_blank=True)
    gender = serializers.IntegerField(required=False)
    marital_status = serializers.IntegerField(required=False)
    nationality = serializers.IntegerField(required=False)
    ethnicity = serializers.IntegerField(required=False)
    employee_status = serializers.IntegerField(required=False)
    contact_info = CreateEmployeeContactSerializer(required=False)
    identity_info = CreateEmployeeIdentitySerializer(required=False)
    bank_accounts = CreateEmployeeBankAccountSerializer(many=True, required=False)
    work_assignments = CreateEmployeeWorkAssignmentStatusSerializer(many=True, required=False)
    shift_assignments = CreateEmployeeShiftAssignmentSerializer(many=True, required=False)
    educations = CreateEmployeeEducationSerializer(many=True, required=False)
    experiences = CreateEmployeeExperienceSerializer(many=True, required=False)
    certificates = CreateEmployeeCertificateSerializer(many=True, required=False)
    custom_values = CreateEmployeeCustomValueSerializer(many=True, required=False)

    def validate(self, data):
        gender = data.get("gender")
        marital_status = data.get("marital_status")
        nationality = data.get("nationality")
        ethnicity = data.get("ethnicity")
        employee_status = data.get("employee_status")
        employee_code = data.get("employee_code")

        if employee_code:
            if Employee.objects.filter(employee_code=employee_code).exists():
                raise ValidationError("Employee code already exists!")

        if gender:
            try: 
                gender = Gender.objects.get(id = gender)
                data["gender"] = gender
            except Gender.DoesNotExist:
                raise ValidationError ("Gender does not exist!")

        if marital_status:
            try: 
                marital_status = MaritalStatus.objects.get(id = marital_status)
                data["marital_status"] = marital_status
            except MaritalStatus.DoesNotExist:
                raise ValidationError ("Marital status does not exist!")
            
        if nationality:
            try:
                nationality = Nationality.objects.get(id = nationality)
                data["nationality"] = nationality
            except Nationality.DoesNotExist:
                raise ValidationError ("Nationality does not exist!")

        if ethnicity:
            try:
                ethnicity = Ethnicity.objects.get(id = ethnicity)
                data["ethnicity"] = ethnicity
            except Ethnicity.DoesNotExist:
                raise ValidationError("Ethnicity does not exist!")

        if employee_status:
            try:
                employee_status = EmployeeStatus.objects.get(id = employee_status)
                data["employee_status"] = employee_status
            except EmployeeStatus.DoesNotExist:
                raise ValidationError("Employee status does not exist!")
            
        return data
    
    def create(self, validated_data):
        contact_data = validated_data.pop("contact_info", None)
        identity_data = validated_data.pop("identity_info", None)
        bank_accounts_data = validated_data.pop("bank_accounts", [])
        work_assignments_data = validated_data.pop("work_assignments", [])
        shift_assignments_data = validated_data.pop("shift_assignments", [])
        educations_data = validated_data.pop("educations", [])
        experiences_data = validated_data.pop("experiences", [])
        certificates_data = validated_data.pop("certificates", [])
        employee_custom_values_data = validated_data.pop("custom_values", [])

        # Tạo Employee chính
        employee = Employee.objects.create(**validated_data)

        # Tạo các nested object
        if contact_data:
            custom_values_data = contact_data.pop("custom_values", [])
            contact = EmployeeContact.objects.create(employee=employee, **contact_data)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeContact),
                    object_id=contact.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        if identity_data:
            custom_values_data = identity_data.pop("custom_values", [])
            identity = EmployeeIdentity.objects.create(employee=employee, **identity_data)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeIdentity),
                    object_id=identity.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for bank in bank_accounts_data:
            custom_values_data = bank.pop("custom_values", [])
            bank_account = EmployeeBankAccount.objects.create(employee=employee, **bank)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeBankAccount),
                    object_id=bank_account.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for wa in work_assignments_data:
            custom_values_data = wa.pop("custom_values", [])
            work_assignment = EmployeeWorkAssignment.objects.create(employee=employee, **wa)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeWorkAssignment),
                    object_id=work_assignment.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for sa in shift_assignments_data:
            custom_values_data = sa.pop("custom_values", [])
            shift_assignment = EmployeeShiftAssignment.objects.create(employee=employee, **sa)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeShiftAssignment),
                    object_id=shift_assignment.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for edu in educations_data:
            custom_values_data = edu.pop("custom_values", [])
            education = EmployeeEducation.objects.create(employee=employee, **edu)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeEducation),
                    object_id=education.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for exp in experiences_data:
            custom_values_data = exp.pop("custom_values", [])
            experience = EmployeeExperience.objects.create(employee=employee, **exp)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeExperience),
                    object_id=experience.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for cert in certificates_data:
            custom_values_data = cert.pop("custom_values", [])
            certificate = EmployeeCertificate.objects.create(employee=employee, **cert)

            for cv_data in custom_values_data:
                EmployeeCustomValue.objects.create(
                    content_type=ContentType.objects.get_for_model(EmployeeCertificate),
                    object_id=certificate.id,
                    custom_field=cv_data["custom_field"],
                    value_text=cv_data.get("value_text"),
                    value_number=cv_data.get("value_number"),
                    value_date=cv_data.get("value_date"),
                    value_boolean=cv_data.get("value_boolean"),
                    is_active=True
                )

        for cv_data in employee_custom_values_data:
            EmployeeCustomValue.objects.create(
                content_type=ContentType.objects.get_for_model(Employee),
                object_id=employee.id,
                custom_field=cv_data["custom_field"],
                value_text=cv_data.get("value_text"),
                value_number=cv_data.get("value_number"),
                value_date=cv_data.get("value_date"),
                value_boolean=cv_data.get("value_boolean"),
                is_active=True
            )

        return employee
        