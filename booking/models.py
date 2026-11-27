

# ==============================================================================
# Import Django and project modules
# ==============================================================================
from django.db import models
from django.conf import settings
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
from catalogs.models import Service
from contents.models import Pricing, ProposedMode
# ==============================================================================




# ==============================================================================
# ==============================================================================
class Booking(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Client Information
    # Submitted by the client through the public booking form.
    # Stored directly on the booking so the client does not need an account yet.
    # --------------------------------------------------------------------------
    full_name = models.CharField(max_length=255, verbose_name="Nom complet")
    email     = models.EmailField(verbose_name="Email")
    phone     = models.CharField(max_length=20, verbose_name="Téléphone")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Selected Service & Pricing
    # Each booking must reference:
    # - a Service (what the client wants)
    # - a Pricing (the chosen pricing option for that service)
    #
    # PROTECT prevents deleting the service/pricing while bookings are linked.
    # limit_choices_to restricts the admin form to active records only.
    # --------------------------------------------------------------------------
    service = models.ForeignKey(
        Service,
        on_delete=models.PROTECT,
        related_name="bookings",
        limit_choices_to={"is_active": True},
        verbose_name="Service",
        help_text="Le service demandé par le client",
    )
    price = models.ForeignKey(
        Pricing,
        on_delete=models.PROTECT,
        related_name="bookings",
        limit_choices_to={"is_active": True},
        verbose_name="Tarif",
        help_text="Le tarif choisi pour ce service",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Booking Status
    # Tracks the booking lifecycle from submission to conversion:
    # - pending   : just submitted, waiting for admin review
    # - confirmed : admin accepted, meeting to be scheduled
    # - cancelled : client or admin cancelled
    # - converted : meeting succeeded, project created
    # --------------------------------------------------------------------------
    class Status(models.TextChoices):
        PENDING   = "pending", "En attente"
        CONFIRMED = "confirmed", "Confirmée"
        CANCELLED = "cancelled", "Annulée"
        CONVERTED = "converted", "Convertie"

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True, verbose_name="Statut")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Notes
    # - client_note : free message written by the client in the booking form
    # - admin_note  : internal note written by the admin (not visible to client)
    # --------------------------------------------------------------------------
    client_note = models.TextField(blank=True, verbose_name="Note du client")
    admin_note  = models.TextField(blank=True, verbose_name="Note de l'admin")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Réservation"
        verbose_name_plural = "Réservations"
        # Displays bookings from newest to oldest.
        ordering = ["-created_at"]
        # Optimizes queries filtering by status, service, and creation date.
        indexes = [
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["service", "status"]),
        ]
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"{self.full_name} - {self.service.title} - {self.price.price}"
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# 
# ==============================================================================
# ==============================================================================
class Meeting(BaseModel):

    # --------------------------------------------------------------------------
    # Related Booking
    # Each meeting is linked to a single booking (the request that triggered it).
    # PROTECT prevents deleting a booking while meetings are still attached.
    # --------------------------------------------------------------------------
    booking = models.OneToOneField(
        Booking,
        on_delete=models.PROTECT,
        related_name="meeting",
        verbose_name="Réservation",
        help_text="La réservation liée à cette réunion",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meeting Schedule
    # Date and time of the meeting, chosen by the admin when planning.
    # --------------------------------------------------------------------------
    date_time = models.DateTimeField(verbose_name="Date et heure")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meeting Mode
    # How the meeting will take place (in person, Zoom, Google Meet, phone...).
    # References the ProposedMode model, which is managed from the admin.
    # PROTECT prevents deleting a mode while meetings still use it.
    # --------------------------------------------------------------------------
    mode = models.ForeignKey(
        ProposedMode,
        on_delete=models.PROTECT,
        related_name="meetings",
        limit_choices_to={"is_active": True},
        verbose_name="Mode de réunion",
        help_text="Comment la réunion va se dérouler",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Online Meeting Link
    # Optional — only required when the mode is online (Zoom, Google Meet...).
    # Empty for in-person or phone meetings.
    # --------------------------------------------------------------------------
    link = models.URLField(blank=True, verbose_name="Lien de réunion")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Staff Members
    # Employees and/or admins who will attend the meeting.
    # ManyToMany because a meeting can involve multiple staff members.
    # limit_choices_to restricts the choices to staff users only (not clients).
    # --------------------------------------------------------------------------
    staff = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="meetings",
        limit_choices_to={"is_staff": True},
        verbose_name="Participants (staff)",
        help_text="Employés et/ou admins qui participent à la réunion",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Notes
    # Internal notes written by the admin before or after the meeting
    # (e.g. agenda, outcome, follow-up actions).
    # --------------------------------------------------------------------------
    note = models.TextField(blank=True, verbose_name="Note")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meeting Status
    # Tracks the meeting lifecycle:
    # - scheduled : planned, not started yet
    # - done      : meeting happened successfully
    # - cancelled : meeting cancelled
    # - no_show   : client or staff did not attend
    # --------------------------------------------------------------------------
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Planifiée"
        DONE      = "done", "Terminée"
        CANCELLED = "cancelled", "Annulée"
        NO_SHOW   = "no_show", "Absent"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED,
        db_index=True,
        verbose_name="Statut",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Réunion"
        verbose_name_plural = "Réunions"
        # Displays meetings from the most recent schedule first.
        ordering = ["-date_time"]
        # Optimizes queries filtering by status, booking, and scheduled date.
        indexes = [
            models.Index(fields=["status", "date_time"]),
            models.Index(fields=["booking", "status"]),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Validation
    # --------------------------------------------------------------------------
    def clean(self):
        # Run Django's default model validation before custom checks.
        super().clean()
        # Ensures online meetings always have a link.
        if self.mode_id and self.mode.is_online and not self.link:
            raise ValidationError({"link": "Un lien est requis pour une réunion en ligne"})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"{self.booking.full_name} - {self.scheduled_at:%Y-%m-%d %H:%M} - {self.mode.name}"
    # --------------------------------------------------------------------------
# ==============================================================================