from synex.filters import synexDateFilter
from .models import Users, UsersDevices


class UsersFilter(synexDateFilter):
    class Meta:
        model = Users
        fields = (
            'createdAt',
            'updatedAt',
            'is_active',
            'is_superuser',
            'is_staff',
            'level'
        )


class UsersDevicesFilter(synexDateFilter):
    class Meta:
        model = UsersDevices
        fields = (
            'createdAt',
            'updatedAt',
            'userId',
        )
