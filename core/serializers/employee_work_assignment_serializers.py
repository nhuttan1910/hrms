from rest_framework import serializers
from core.models import EmploymentType, JobRole, EmployeeWorkAssignmentStatus, JobTitle



class EmployeeWorkAssignmentStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeWorkAssignmentStatus
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateEmployeeWorkAssignmentStatusSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=True,
        max_length=100,
        error_messages={
            "required": "Please enter your code!",
            "max_length": "Code cannot be more than 100 characters!",
        }
    )
    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = EmployeeWorkAssignmentStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if EmployeeWorkAssignmentStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateEmployeeWorkAssignmentStatusSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=False,
        max_length=100,
        error_messages={
            "max_length": "Code cannot be more than 100 characters!",
        }
    )

    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = EmployeeWorkAssignmentStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]


    def validate(self, attrs):
        code = attrs.get("code")
        if code and EmployeeWorkAssignmentStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class JobTitleSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobTitle
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateJobTitleSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=True,
        max_length=100,
        error_messages={
            "required": "Please enter your code!",
            "max_length": "Code cannot be more than 100 characters!",
        }
    )

    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = JobTitle
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if JobTitle.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateJobTitleSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=False,
        max_length=100,
        error_messages={
            "max_length": "Code cannot be more than 100 characters!",
        }
    )

    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = JobTitle
        fields = [
            "code",
            "name",
            "description",
            "is_active"]


    def validate(self, attrs):
        code = attrs.get("code")
        if code and JobTitle.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class JobRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobRole
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateJobRoleSerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = JobRole
        fields = [
            "name",
            "description",
            "is_active"]


class UpdateJobRoleSerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = JobRole
        fields = [
            "name",
            "description",
            "is_active"]


class EmploymentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmploymentType
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]

class CreateEmploymentTypeSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=True,
        max_length=100,
        error_messages={
            "required": "Please enter your code!",
            "max_length": "Code cannot be more than 100 characters!",
        }
    )

    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = EmploymentType
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if EmploymentType.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs

class UpdateEmploymentTypeSerializer(serializers.ModelSerializer):

    code = serializers.CharField(
        required=False,
        max_length=100,
        error_messages={
            "max_length": "Code cannot be more than 100 characters!",
        }
    )

    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = EmploymentType
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and EmploymentType.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs
