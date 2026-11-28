

# ==============================================================================
# Imports
# ==============================================================================
from django.db import migrations
from django.contrib.auth.hashers import make_password
# ==============================================================================


# ==============================================================================
# Create Default Users
# ==============================================================================
def create_default_users(apps, schema_editor):

    User = apps.get_model("accounts", "User")
    db_alias = schema_editor.connection.alias

    default_users = [
        {
            "username": "admin",
            "email": "admin@example.com",
            "full_name": "System Administrator",
            "role": "ADMIN",
            "phone": "1234567890",
            "is_staff": True,
            "is_superuser": True,
            "is_active": True,
            "password": make_password("Admin1234!"),
        },
        {
            "username": "employee",
            "email": "employee@example.com",
            "full_name": "Default Employee",
            "role": "EMPLOYEE",
            "phone": "1234567891",
            "is_staff": True,
            "is_superuser": False,
            "is_active": True,
            "password": make_password("Employee1234!"),
        },
        {
            "username": "client",
            "email": "client@example.com",
            "full_name": "Default Client",
            "role": "CLIENT",
            "phone": "1234567892",
            "is_staff": False,
            "is_superuser": False,
            "is_active": True,
            "password": make_password("Client1234!"),
        },
    ]

    for user_data in default_users:

        username = user_data["username"]

        User.objects.using(db_alias).get_or_create(
            username=username,
            defaults=user_data,
        )
# ==============================================================================


# ==============================================================================
# Migration
# ==============================================================================
class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
        ("accounts", "0002_alter_user_phone"),
    ]

    operations = [
        migrations.RunPython(
            create_default_users,
            migrations.RunPython.noop,
        ),
    ]

# ==============================================================================
