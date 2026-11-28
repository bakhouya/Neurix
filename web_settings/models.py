

# ==============================================================================
# ==============================================================================
from django.db import models
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
# ==============================================================================



# ==============================================================================
# PlatformSettings Model
# Singleton: only one record for the entire platform.
# Stores global branding, contact information, and social media links.)
# ==============================================================================
class PlatformSettings(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Singleton Protection
    # singleton_key : fixed unique key (always 1) to prevent multiple records.
    # --------------------------------------------------------------------------
    singleton_key = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Branding
    # - logo        : main platform logo displayed across the website.
    # - favicon     : small icon displayed in the browser tab.
    # - title       : platform name displayed in the website.
    # - description : general description of the platform.
    # --------------------------------------------------------------------------
    logo        = models.ImageField(upload_to=upload_to("settings/logo"), null=True, blank=True, verbose_name="Logo")
    favicon     = models.ImageField(upload_to=upload_to("settings/favicon"), null=True, blank=True, verbose_name="Favicon")
    title       = models.CharField(max_length=255, verbose_name="Titre du site")
    description = models.TextField(blank=True, verbose_name="Description")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Contact
    # - email   : official platform contact email.
    # - phone   : official platform contact phone number.
    # - address : physical or business address of the platform.
    # --------------------------------------------------------------------------
    email       = models.EmailField(blank=True, verbose_name="Email")
    phone       = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    address     = models.CharField(max_length=255, blank=True, verbose_name="Adresse")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Social Media
    # - facebook  : official Facebook page URL.
    # - instagram : official Instagram profile URL.
    # - linkedin  : official LinkedIn profile URL.
    # - twitter   : official Twitter / X profile URL.
    # - youtube   : official YouTube channel URL.
    # --------------------------------------------------------------------------
    facebook    = models.URLField(blank=True, verbose_name="Facebook")
    instagram   = models.URLField(blank=True, verbose_name="Instagram")
    linkedin    = models.URLField(blank=True, verbose_name="LinkedIn")
    twitter     = models.URLField(blank=True, verbose_name="Twitter / X")
    youtube     = models.URLField(blank=True, verbose_name="YouTube")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # - verbose_name       : singular name displayed in Django Admin.
    # - verbose_name_plural: plural name displayed in Django Admin.
    # - CheckConstraint    : ensures singleton_key is always equal to 1.
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Paramètres de la plateforme"
        verbose_name_plural = "Paramètres de la plateforme"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(singleton_key=1),
                name="platform_settings_singleton_key_must_be_one",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Load Method
    # - Retrieves the existing platform settings record.
    # - Creates the record automatically if it does not exist.
    # - Guarantees that the same singleton record is always returned.
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(singleton_key=1)
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # - Returns the platform title.
    # - Falls back to a default label if the title is empty.
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title or "Paramètres de la plateforme"
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# 
# 
# ==============================================================================
# Policy Model
# Singleton: only one policy record for the entire platform.
# Stores the platform's general policies and legal information.
# ==============================================================================
class Policy(BaseModel):

    # --------------------------------------------------------------------------
    # Singleton Protection
    # Only one policy record should exist for the whole platform.
    # --------------------------------------------------------------------------
    singleton_key = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Content
    # - title       : short heading displayed at the top of the policy page
    # - description : full policy text (long, may contain multiple paragraphs)
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # - verbose_name       : singular name displayed in Django Admin.
    # - verbose_name_plural: plural name displayed in Django Admin.
    # - CheckConstraint    : ensures singleton_key is always equal to 1.
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Politique"
        verbose_name_plural = "Politiques"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(singleton_key=1),
                name="policy_singleton_key_must_be_one",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Load Method
    # - Retrieves the existing policy record.
    # - Creates the record automatically if it does not exist.
    # - Guarantees that the same singleton record is always returned.
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(singleton_key=1)
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # - Returns the policy title.
    # - Falls back to a default label if the title is empty.
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title or "Politique"
    # --------------------------------------------------------------------------
# ==============================================================================