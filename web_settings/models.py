

# ==============================================================================
# ==============================================================================
from django.db import models
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
# ==============================================================================



# ==============================================================================
# PlatformSettings Model (Singleton: only one record for the whole platform)
# ==============================================================================
class PlatformSettings(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Singleton Protection
    # --------------------------------------------------------------------------
    singleton_key = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Branding
    # --------------------------------------------------------------------------
    logo        = models.ImageField(upload_to=upload_to("settings/logo"), null=True, blank=True, verbose_name="Logo")
    favicon     = models.ImageField(upload_to=upload_to("settings/favicon"), null=True, blank=True, verbose_name="Favicon")
    title       = models.CharField(max_length=255, verbose_name="Titre du site")
    description = models.TextField(blank=True, verbose_name="Description")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Contact
    # --------------------------------------------------------------------------
    email       = models.EmailField(blank=True, verbose_name="Email")
    phone       = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    address     = models.CharField(max_length=255, blank=True, verbose_name="Adresse")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Social Media (optional — useful for the footer)
    # --------------------------------------------------------------------------
    facebook    = models.URLField(blank=True, verbose_name="Facebook")
    instagram   = models.URLField(blank=True, verbose_name="Instagram")
    linkedin    = models.URLField(blank=True, verbose_name="LinkedIn")
    twitter     = models.URLField(blank=True, verbose_name="Twitter / X")
    youtube     = models.URLField(blank=True, verbose_name="YouTube")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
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
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(singleton_key=1)
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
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
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(singleton_key=1)
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title or "Politique"
    # --------------------------------------------------------------------------
# ==============================================================================