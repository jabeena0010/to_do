from rest_framework import serializers
from api_app.models import TaskApiModel

class TaskSerializers(serializers.ModelSerializer):

    class Meta:

        model = TaskApiModel

        fields = "__all__"