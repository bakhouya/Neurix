

# ==============================================================================
# Import Django and project modules
# ==============================================================================
from django.db import models
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
# ==============================================================================


# ==============================================================================
# Section Type Model
# Defines all available sections that can be managed through the website.
# Each section has a unique key used internally to identify it across the
# application, while its display label is used in Django Admin and forms.
# These predefined choices prevent creating sections with arbitrary keys
# and ensure consistency when linking content models to their parent sections.
# ==============================================================================
class SectionType(models.TextChoices):
    HERO = "hero", "Hero"
    ABOUT = "about", "About"
    PROJECTS = "projects", "Projects"
    SERVICES = "services", "Services"
    SECTORS = "sectors", "Sectors"
    ETAPS = "etaps", "Étapes"
    QUALITY = "quality", "Quality"
    CONTACT = "contact", "Contact"
    FAQS = "faqs", "FAQs"
    TESTIMONIALS = "testimonials", "Avis clients"
# ==============================================================================


# ==============================================================================
# Section Setting Model
# Stores the configuration and display content of each website section.
# It allows administrators to manage section titles, descriptions,
# visibility and display order without modifying the frontend code.
# Each predefined section can only have one configuration record,
# enforced by the unique constraint on the key field.
# Other content models can reference this model to organize their records
# under the appropriate parent section.
# ==============================================================================
class SectionSetting(BaseModel):
    # --------------------------------------------------------------------------
    # Identifies the section using one of the predefined SectionType choices.
    # The unique constraint ensures that each section type has only one
    # configuration record in the database.
    # This key is also used by other models to validate their parent section.
    # --------------------------------------------------------------------------
    key        = models.CharField(max_length=100, unique=True, choices=SectionType.choices, verbose_name="Section")
    # Main heading displayed for this content
    title      = models.CharField(max_length=255, blank=True, verbose_name="Titre")
    # Additional text that completes the main title.
    # Although stored separately in the database, the subtitle is considered
    # part of the same heading. In the frontend, it is displayed alongside
    # the title using a different color to create a visual distinction.
    subtitle   = models.CharField(max_length=255, blank=True, verbose_name="Sous-titre")
    # Detailed description text for this section.
    # This field is optional and can be used to provide additional context
    # or introductory text for the section.
    description= models.TextField(blank=True, verbose_name="Description")
    # Whether this section should be displayed on the website.
    # When set to False, the section will be hidden from visitors.
    is_active  = models.BooleanField(default=True, db_index=True, verbose_name="Statut")
    # Display order for sections on the website.
    # Sections are sorted by this field in ascending order.
    order      = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Paramètre de section"
        verbose_name_plural = "Paramètres des sections"
        ordering = ["order", "key"]
        indexes = [
            models.Index(fields=["is_active", "order"]),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.key
    # --------------------------------------------------------------------------
# ==============================================================================
    





# ==============================================================================
# Pricing Model
# ==============================================================================
class Pricing(BaseModel):

    # --------------------------------------------------------------------------
    # Content (only what's needed for the booking select)
    # --------------------------------------------------------------------------
    label    = models.CharField(max_length=255, verbose_name="Libellé")
    price    = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix")
    currency = models.CharField(max_length=10, default="MAD", verbose_name="Devise")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Tarif"
        verbose_name_plural = "Tarifs"
        ordering = ["created_at"]
        indexes = [
            models.Index(fields=["is_active", "price", "currency"]),
        ]
        constraints = [
            # Prevent duplicate labels within the same service
            models.UniqueConstraint(
                fields=["label"],
                name="unique_pricing_label",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"{self.label} ({self.price} {self.currency})"
    # --------------------------------------------------------------------------
# ==============================================================================

# ==============================================================================
# ProposedMode Model
# ==============================================================================
class ProposedMode(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Content
    # Name of the mode (Présentiel, Zoom, Google Meet, Téléphone...).
    # is_online determines whether a meeting link is required.
    # --------------------------------------------------------------------------
    name      = models.CharField(max_length=100, unique=True, verbose_name="Nom")
    is_online = models.BooleanField(default=False, verbose_name="En ligne")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    image     = models.ImageField(upload_to=upload_to("contents/modes"), null=True, blank=True, verbose_name="Image")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Mode de réunion"
        verbose_name_plural = "Modes de réunion"
        ordering = ["name"]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.name
    # --------------------------------------------------------------------------
# ==============================================================================