from rest_framework import serializers
from django.utils import timezone
from .models import Task
import math

class TaskSerializer(serializers.ModelSerializer):
    days_left = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'created_at',
            'updated_at',
            'due_date',
            'completed',
            'days_left',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'days_left']

    def get_days_left(self, obj: Task):
        if not obj.due_date:
            return None

        now = timezone.now()
        diff = obj.due_date - now
        days = math.ceil(diff.total_seconds() / 86400)
        return max(days, 0)
