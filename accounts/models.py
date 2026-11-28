

# ==============================================================================
# Import Django and project modules
# ==============================================================================
import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.conf import settings
from django.utils import timezone

from utils.BaseModel import BaseModel
# ==============================================================================


# ==============================================================================
# User Model
# Custom user model extending Django's AbstractUser
# ==============================================================================
class User(AbstractUser):

    # --------------------------------------------------------------------------
    # User Roles
    # Defines the different types of accounts in the platform
    # --------------------------------------------------------------------------
    class Role(models.TextChoices):
        ADMIN    = "admin", "Admin"
        EMPLOYEE = "employee", "Employee"
        CLIENT   = "client", "Client"
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # Personal Information
    # --------------------------------------------------------------------------
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    email       = models.EmailField(unique=True)
    full_name   = models.CharField(max_length=255)
    phone       = models.CharField(unique=True, max_length=20, blank=True)
    role        = models.CharField(max_length=20, choices=Role.choices, default=Role.CLIENT)

    is_busy = models.BooleanField(default=False, db_index=True)
    # --------------------------------------------------------------------------
      
    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        indexes = [
            models.Index(fields=["email"]),           
            models.Index(fields=["role", "is_active"]),   
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # Returns the user's full name or username
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.full_name or self.username
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Role Validation
    # Ensures that the account role and Django superuser status are consistent
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()

        if self.role == self.Role.ADMIN and not self.is_superuser:
            raise ValidationError({"role": "Un compte administrateur doit être un superutilisateur."})

        if self.is_superuser and self.role != self.Role.ADMIN:
            raise ValidationError({"role": "Un superutilisateur doit avoir le rôle administrateur."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Account Type Properties
    # Provides convenient checks for the user's role
    # --------------------------------------------------------------------------
    @property
    def is_client(self):
        return self.role == self.Role.CLIENT

    @property
    def is_employee(self):
        return self.role == self.Role.EMPLOYEE
    
    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# 
# 
# ==============================================================================
# Employee Profile Model
# Stores additional information specific to employees
# ==============================================================================
class EmployeeProfile(BaseModel):
    # --------------------------------------------------------------------------
    # Employee Relationship
    # Each employee can have only one profile
    # --------------------------------------------------------------------------
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="employee_profile",
        limit_choices_to={"role": User.Role.EMPLOYEE},
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Assigned Services
    # Services that the employee is qualified to handle
    # --------------------------------------------------------------------------
    services  = models.ManyToManyField("catalogs.Service", related_name="assigned_employees", blank=True)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Employment Information
    # --------------------------------------------------------------------------
    hire_date = models.DateField(null=True, blank=True)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta Configuration
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Employee Profile"
        verbose_name_plural = "Employee Profiles"
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Validation
    # Ensures that only employee accounts can have an employee profile
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        if self.user_id and self.user.role != User.Role.EMPLOYEE:
            raise ValidationError({"user": "Seuls les employés peuvent avoir un profil employé."})
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"Employee: {self.user.email}"
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# 
# 
# ==============================================================================
# Employee Attendance Model
# Records employee check-in and check-out times
# ==============================================================================
class EmployeeAttendance(BaseModel):

    # --------------------------------------------------------------------------
    # Employee Relationship
    # Each attendance record belongs to one employee
    # --------------------------------------------------------------------------
    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="attendance_records",
        limit_choices_to={"role": User.Role.EMPLOYEE},
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Attendance Times
    # check_in: Employee arrival time
    # check_out: Employee departure time
    # A null check_out indicates an open attendance session
    # --------------------------------------------------------------------------
    check_in  = models.DateTimeField(default=timezone.now)
    check_out = models.DateTimeField(null=True, blank=True)
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # Meta Configuration
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Employee Attendance"
        verbose_name_plural = "Employee Attendances"

        ordering = ["-check_in"]

        # Prevents an employee from having multiple open attendance sessions
        constraints = [
            models.UniqueConstraint(
                fields=["employee"],
                condition=models.Q(check_out__isnull=True),
                name="unique_open_attendance_per_employee",
            ),
        ]

        indexes = [
            models.Index(
                fields=["employee", "-check_in"],
                name="attendance_employee_date_idx",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Validation
    # Ensures that attendance records belong to employees
    # Also prevents checkout time from being earlier than check-in time
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        if self.employee_id and self.employee.role != User.Role.EMPLOYEE:
            raise ValidationError({"employee": "Seuls les employés peuvent enregistrer leur présence."})

        if self.check_out and self.check_out < self.check_in:
            raise ValidationError({"check_out": "L'heure de sortie doit être postérieure à l'heure d'entrée."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"{self.employee.email} @ {self.check_in:%Y-%m-%d %H:%M}"
    # --------------------------------------------------------------------------  
# ==============================================================================
