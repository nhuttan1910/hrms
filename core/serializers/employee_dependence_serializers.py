
from rest_framework import serializers
from core.models import EmployeeStatus, Gender, MaritalStatus, Nationality, Ethnicity

class EmployeeStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeStatus
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateEmployeeStatusSerializer(serializers.ModelSerializer):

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
        model = EmployeeStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if EmployeeStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateEmployeeStatusSerializer(serializers.ModelSerializer):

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
        model = EmployeeStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]


    def validate(self, attrs):
        code = attrs.get("code")
        if code and EmployeeStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class GenderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gender
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateGenderSerializer(serializers.ModelSerializer):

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
        model = Gender
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if Gender.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateGenderSerializer(serializers.ModelSerializer):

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
        model = Gender
        fields = [
            "code",
            "name",
            "description",
            "is_active"]


    def validate(self, attrs):
        code = attrs.get("code")
        if code and Gender.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class MaritalStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaritalStatus
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateMaritalStatusSerializer(serializers.ModelSerializer):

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
        model = MaritalStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and MaritalStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateMaritalStatusSerializer(serializers.ModelSerializer):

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
        model = MaritalStatus
        fields = [
            "code",
            "name",
            "description",
            "is_active"]


    def validate(self, attrs):
        code = attrs.get("code")
        if code and MaritalStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class NationalitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Nationality
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]

class CreateNationalitySerializer(serializers.ModelSerializer):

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
        model = Nationality
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if Nationality.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs

class UpdateNationalitySerializer(serializers.ModelSerializer):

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
        model = Nationality
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and Nationality.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class EthnicitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Ethnicity
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateEthnicitySerializer(serializers.ModelSerializer):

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
        model = Ethnicity
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if Ethnicity.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateEthnicitySerializer(serializers.ModelSerializer):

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
        model = Ethnicity
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and Ethnicity.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs
