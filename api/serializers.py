from rest_framework import serializers

from main.models import Student, Group, Teacher


class StudentModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class StudentSerializer(serializers.Serializer):
    avatar = serializers.ImageField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    age = serializers.IntegerField()
    phone_number = serializers.CharField()
    parent_phone_number = serializers.CharField()
    group = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())

    def create(self, validated_data):
        Student.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.avatar = validated_data.get('avatar', instance.avatar)
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.age = validated_data.get('age', instance.age)
        instance.phone_number = validated_data.get('phone_number', instance.phone_number)
        instance.parent_phone_number = validated_data.get('parent_phone_number', instance.parent_phone_number)
        instance.group = validated_data.get('group', instance.group)
        instance.save()
        return instance


class GroupModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = "__all__"



class TeacherModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"