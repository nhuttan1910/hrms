from django.core.exceptions import ValidationError
from rest_framework import serializers
from datetime import datetime, timedelta

from core.models import WorkShift

class WorkShiftSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkShift
        fields = ["id", "name", "code", "start_time", "end_time", "break_start_time", "break_end_time", "working_hours",
        "description", "is_overnight", "is_active"]

class CreateWorkShiftSerializer(serializers.Serializer):
    name = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter your name!",
            "blank": "Name cannot be empty!",
        }
    )
    code = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter your code!",
            "blank": "Code cannot be empty!",
        }
    )
    start_time = serializers.TimeField(
        required=True,
        error_messages={
            "required": "Please enter start time!",
            "invalid": "Enter a valid start time!",
        }
    )
    end_time = serializers.TimeField(
        required=True,
        error_messages={
            "required": "Please enter end time!",
            "invalid": "Enter a valid end time!",
        }
    )
    break_start_time = serializers.TimeField(
        required=False,
        error_messages={
            "invalid": "Enter a valid break start time!",
        }
    )
    break_end_time = serializers.TimeField(
        required=False,
        error_messages={
            "invalid": "Enter a valid break end time!",
        }
    )
    description = serializers.CharField(required=False, allow_blank=True)
    is_overnight = serializers.BooleanField(
        required=False,
        error_messages={
            "required": "Please specify if the shift is overnight!"
        }
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = WorkShift
        fields = [
            "name",
            "code",
            "start_time",
            "end_time",
            "break_start_time",
            "break_end_time",
            "working_hours",
            "description",
            "is_overnight",
            "is_active"
        ]

    def validate(self, data):
        start_time = data.get("start_time")
        end_time = data.get("end_time")
        break_start_time = data.get("break_start_time")
        break_end_time = data.get("break_end_time")

        if start_time and end_time and start_time >= end_time:
            raise ValidationError("Start time must be before end time!")

        if break_start_time and break_end_time and break_start_time >= break_end_time:
            raise ValidationError("Break start time must be before break end time!")
        
        total_work = datetime.combine(datetime.min, end_time) - datetime.combine(datetime.min, start_time)
        total_break = timedelta(0)
        if break_start_time and break_end_time:
            total_break = datetime.combine(datetime.min, break_end_time) - datetime.combine(datetime.min, break_start_time)

        working_hours = total_work - total_break

        data["working_hours"] = working_hours.total_seconds()/3600

        return data
    
    def create(self, validated_data):
        work_shift = WorkShift.objects.create(**validated_data)
        return work_shift
    
class UpdateWorkShiftSerializer(serializers.Serializer):
    name = serializers.CharField(required=False, error_messages={"blank": "Name cannot be empty!"})
    code = serializers.CharField(required=False, error_messages={"blank": "Code cannot be empty!"})
    start_time = serializers.TimeField(required=False, error_messages={"invalid": "Enter a valid start time!"})
    end_time = serializers.TimeField(required=False, error_messages={"invalid": "Enter a valid end time!"})
    break_start_time = serializers.TimeField(required=False, error_messages={"invalid": "Enter a valid break start time!"})
    break_end_time = serializers.TimeField(required=False, error_messages={"invalid": "Enter a valid break end time!"})
    description = serializers.CharField(required=False, allow_blank=True)
    is_overnight = serializers.BooleanField(required=False)
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = WorkShift
        fields = [
            "name",
            "code",
            "start_time",
            "end_time",
            "break_start_time",
            "break_end_time",
            "working_hours",
            "description",
            "is_overnight",
            "is_active"
        ]

    def validate(self, data):
        start_time = data.get("start_time", self.instance.start_time)
        end_time = data.get("end_time", self.instance.end_time)
        break_start_time = data.get("break_start_time", self.instance.break_start_time)
        break_end_time = data.get("break_end_time", self.instance.break_end_time)

        if start_time and end_time and start_time >= end_time:
            raise ValidationError("Start time must be before end time!")

        if break_start_time and break_end_time and break_start_time >= break_end_time:
            raise ValidationError("Break start time must be before break end time!")
        
        total_work = datetime.combine(datetime.min, end_time) - datetime.combine(datetime.min, start_time)
        total_break = timedelta(0)
        if break_start_time and break_end_time:
            total_break = datetime.combine(datetime.min, break_end_time) - datetime.combine(datetime.min, break_start_time)

        working_hours = total_work - total_break

        data["working_hours"] = working_hours.total_seconds()/3600

        return data
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance
    