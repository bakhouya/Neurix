
# ==============================================================================
# Import Django and project modules
# ==============================================================================
from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from utils.BaseModel import BaseModel
from utils.helpers.models_mixins import FileDeleteMixin, upload_to 
from contents.models import SectionSetting, SectionType  
# ==============================================================================


# ==============================================================================
# Service Model
# Stores the services offered by the company and displayed on the website.
# Each service belongs to the Services section and contains its own title,
# description and optional image.
# Multiple services can be created and managed independently.
# ==============================================================================
class Service(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Relation avec la section parente (SectionSetting)
    # Links each service to its parent SectionSetting record.
    # ForeignKey allows multiple services to belong to the same section.
    # PROTECT prevents deleting the parent section while services are linked to it.
    # limit_choices_to restricts the available section choices in Django forms
    # and admin to the section whose key is 'services'.
    # --------------------------------------------------------------------------
    section = models.ForeignKey(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="services",
        limit_choices_to={"key": SectionType.SERVICES},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='services'",
    )
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # Contenu
    # Main title used to identify the service.
    # Detailed information describing the service.
    # This field is optional to allow services without a description.
    # Optional image to visually represent the service.
    # Boolean flag to enable or disable the service on the website.
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    image       = models.ImageField(upload_to=upload_to("services"), null=True, blank=True, verbose_name="Image")
    # Controls whether the service is visible on the public website.
    # Inactive services remain stored in the database but can be excluded
    # from public API responses.
    is_active   = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------
    

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"
        # Displays the oldest services first.
        ordering = ["created_at"]
        # Optimizes queries filtering by section, active status and creation date.
        indexes = [
            models.Index(fields=["section", "is_active", "created_at"]),
        ]
        constraints = [
            # Empêche d'avoir 2 services avec le même titre dans la même section
            models.UniqueConstraint(
                fields=["section", "title"],
                name="unique_service_title_per_section",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Validation
    # Run Django's default model validation before custom checks.
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        # Ensures that every service is linked to the correct parent section.
        if self.section_id and self.section.key != SectionType.SERVICES:
            raise ValidationError({"section": "La section parente doit avoir la clé 'services'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # Returns the service title when displayed in the admin or Django shell.
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# ==============================================================================
# Sector Model
# Stores the business sectors served by the company.
# Each sector belongs to the Sectors section and can contain its own title,
# description and image.
# Multiple sectors can be created and managed independently.
# ==============================================================================
class Sector(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Relation avec la section parente (SectionSetting)
    # Links each sector to its parent SectionSetting record.
    # ForeignKey allows multiple sectors to belong to the same section.
    # PROTECT prevents deleting the parent section while sectors are linked to it
    #
    # limit_choices_to restricts the available section choices in Django forms
    # and admin to the section whose key is 'sectors'
    # --------------------------------------------------------------------------
    section = models.ForeignKey(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="sectors",
        limit_choices_to={"key": SectionType.SECTORS},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='sectors'",
    )
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # Contenu
    # Name of the business sector
    # Additional information describing the sector (This field is optional)
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    # Optional image representing the business sector.
    # Uploaded files are stored in the dedicated sectors directory.
    image       = models.ImageField(upload_to=upload_to("sectors"), null=True, blank=True, verbose_name="Image")
    # Controls whether the sector is visible on the public website.
    # Inactive sectors remain stored in the database.
    is_active   = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Secteur"
        verbose_name_plural = "Secteurs"
        # Displays sectors from oldest to newest.
        ordering = ["created_at"]
        # Optimizes queries filtering by section, activity status, and creation date.
        indexes = [
            models.Index(fields=["section", "is_active", "created_at"]),
        ]
        # Ensures each sector title is unique within its parent section.
        constraints = [
            models.UniqueConstraint(
                fields=["section", "title"],
                name="unique_sector_title_per_section",
            ),
        ]
    # --------------------------------------------------------------------------


    # --------------------------------------------------------------------------
    # Model Validation
    # --------------------------------------------------------------------------
    def clean(self):
        # Run Django's default model validation before custom checks.
        super().clean()
        # Ensures that every sector is linked to the correct parent section.
        if self.section_id and self.section.key != SectionType.SECTORS:
            raise ValidationError({"section": "La section parente doit avoir la clé 'sectors'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# ==============================================================================
# Quality Model
# Stores the quality standards, strengths and commitments of the company.
# Each quality item belongs to the Quality section and contains a title,
# description and optional image.
# Multiple quality items can be created and managed independently.
# ==============================================================================
class Quality(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Relation avec la section parente (SectionSetting)
    # Links each quality item to its parent SectionSetting record.
    # ForeignKey allows multiple quality items to belong to the same section.
    # PROTECT prevents deleting the parent section while quality items
    # are still linked to it.
    # limit_choices_to restricts the available section choices in Django forms
    # and admin to the section whose key is 'quality'
    # --------------------------------------------------------------------------
    section = models.ForeignKey(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="qualities",
        limit_choices_to={"key": SectionType.QUALITY},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='quality'",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Contenu
    # Short title describing the quality standard or company commitment.
    # Additional information describing the quality standard (This field is optional).
    # Optional image representing the quality standard.
    # Uploaded files are stored in the dedicated qualities directory.
    # Controls whether the quality item is visible on the public website.
    # Inactive items remain stored in the database.
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    image       = models.ImageField(upload_to=upload_to("qualities"), null=True, blank=True, verbose_name="Image")
    is_active   = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta Configuration & Database Optimization
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Qualité"
        verbose_name_plural = "Qualités"
        ordering = ["created_at"]
        # Database optimization: Composite index for filtering and sorting
        indexes = [
            models.Index(fields=["section", "is_active", "created_at"]),
        ]
        # Database constraint: Ensures unique title within each section
        constraints = [
            models.UniqueConstraint(
                fields=["section", "title"],
                name="unique_quality_title_per_section",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Validation
    # --------------------------------------------------------------------------
    def clean(self):
        # Call parent validation first
        super().clean()
        # Validation: Ensure section is of type QUALITY
        if self.section_id and self.section.key != SectionType.QUALITY:
            raise ValidationError({"section": "La section parente doit avoir la clé 'quality'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title
    # --------------------------------------------------------------------------
# ==============================================================================





# ==============================================================================
# Etape Model
# ==============================================================================
class Etape(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Parent section (must be the 'etaps' section)
    # --------------------------------------------------------------------------
    section = models.ForeignKey(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="etapes",
        limit_choices_to={"key": SectionType.ETAPS},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='etaps'",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Content
    # --------------------------------------------------------------------------
    title       = models.CharField(max_length=255, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    order       = models.PositiveIntegerField(default=0, verbose_name="Ordre")
    is_active   = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Étape"
        verbose_name_plural = "Étapes"
        ordering = ["order", "created_at"]
        indexes = [
            # Optimizes the API query: filter by section + active, order by position
            models.Index(fields=["section", "is_active", "order"]),
        ]
        constraints = [
            # Prevent duplicate etape titles within the same section
            models.UniqueConstraint(
                fields=["section", "title"],
                name="unique_etape_title_per_section",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Validation
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        # Ensure the parent section is really the 'etaps' section
        if self.section_id and self.section.key != SectionType.ETAPS:
            raise ValidationError({"section": "La section parente doit avoir la clé 'etaps'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return f"{self.order}. {self.title}"
    # --------------------------------------------------------------------------
# ==============================================================================
# 
# 
# ==============================================================================
# FAQ Model
# ==============================================================================
class FAQ(BaseModel):

    # --------------------------------------------------------------------------
    # Parent section (must be the 'faqs' section)
    # --------------------------------------------------------------------------
    section = models.ForeignKey(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="faqs",
        limit_choices_to={"key": SectionType.FAQS},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='faqs'",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Content
    # --------------------------------------------------------------------------
    question = models.CharField(max_length=500, verbose_name="Question")
    answer   = models.TextField(verbose_name="Réponse")
    order    = models.PositiveIntegerField(default=0, verbose_name="Ordre")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        ordering = ["order", "created_at"]
        indexes = [
            # Optimizes the API query: filter by section + active, order by position
            models.Index(fields=["section", "is_active", "order"]),
        ]
        constraints = [
            # Prevent duplicate questions within the same section
            models.UniqueConstraint(
                fields=["section", "question"],
                name="unique_faq_question_per_section",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Validation
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        # Ensure the parent section is really the 'faqs' section
        if self.section_id and self.section.key != SectionType.FAQS:
            raise ValidationError({"section": "La section parente doit avoir la clé 'faqs'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.question[:80]  # truncate long questions
    # --------------------------------------------------------------------------
# ==============================================================================




# ==============================================================================
# Stores the content displayed in the website's About section.
# This model follows the Singleton pattern, meaning that only one About record
# is allowed in the database.
# The actual section title, subtitle and description are managed through
# the related SectionSetting model.
# ==============================================================================
class About(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # A fixed value of 1 is used to identify the single allowed record.
    # The unique constraint prevents multiple records from sharing this value,
    # while the database CheckConstraint below ensures that no other value
    # can be stored.
    # --------------------------------------------------------------------------
    singleton_key = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Links this model to its corresponding SectionSetting record.
    # OneToOneField ensures that:
    # - Each About record is linked to only one section.
    # - A section cannot be linked to multiple About records.
    # - The parent section cannot be deleted while this record exists.
    # limit_choices_to filters the available choices in Django forms and admin.
    # The clean() method below provides an additional model-level validation.
    # --------------------------------------------------------------------------
    section = models.OneToOneField(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="about",
        limit_choices_to={"key": SectionType.ABOUT},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='about'",
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Main image displayed in the About section.
    # The image is optional and is stored in the dedicated About upload folder.
    # 
    # Three short features highlighting the company's main advantages.
    # These fields are optional to allow flexible content management. 
    # --------------------------------------------------------------------------
    image     = models.ImageField(upload_to=upload_to("about"), null=True, blank=True, verbose_name="Image")
    feature_1 = models.CharField(max_length=255, blank=True, verbose_name="Feature 1")
    feature_2 = models.CharField(max_length=255, blank=True, verbose_name="Feature 2")
    feature_3 = models.CharField(max_length=255, blank=True, verbose_name="Feature 3")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Configuration
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "À propos"
        verbose_name_plural = "À propos"
        constraints = [
            # Ensures that every About record uses the fixed singleton key.
            # Combined with unique=True, this guarantees that the table
            # cannot contain more than one valid About record.
            models.CheckConstraint(
                condition=models.Q(singleton_key=1),
                name="about_singleton_key_must_be_one",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Load the Single About Record
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        # Retrieves the existing About record using its fixed singleton key.
        # If no record exists, a new one is created and automatically linked
        # to the SectionSetting record whose key is 'about'.
        #
        # The defaults argument is only applied when creating a new record.
        # Existing records are returned without modifying their section.
        obj, _ = cls.objects.get_or_create(
            singleton_key=1,
            defaults={"section": SectionSetting.objects.get(key=SectionType.ABOUT)},
        )
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Model Validation
    # Run the default model validation before applying custom rules.
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        # Ensure that the linked parent section is specifically the About
        # section and prevent linking this record to another section type.
        if self.section_id and self.section.key != SectionType.ABOUT:
            raise ValidationError({"section": "La section parente doit avoir la clé 'about'."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # Provides a human-readable label for the model instance in the admin and logs.
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.section.title or "À propos"
    # --------------------------------------------------------------------------   
# ==============================================================================
# 
# 
# ==============================================================================
# Hero Model (Singleton: only one record for section 'hero')
# ==============================================================================
class Hero(FileDeleteMixin, BaseModel):

    # --------------------------------------------------------------------------
    # Singleton Protection
    # --------------------------------------------------------------------------
    singleton_key = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Parent section (must be the 'hero' section)
    # --------------------------------------------------------------------------
    section = models.OneToOneField(
        SectionSetting,
        on_delete=models.PROTECT,
        related_name="hero",
        limit_choices_to={"key": SectionType.HERO},
        verbose_name="Section parente",
        help_text="Doit être la section avec key='hero'",
        null=True, blank=True,
    )
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Content
    # --------------------------------------------------------------------------
    video = models.FileField(upload_to=upload_to("hero/videos"),null=True, blank=True,verbose_name="Vidéo",help_text="Vidéo de fond (mp4, webm)")
    title = models.CharField(max_length=255, verbose_name="Titre")
    subtitle = models.CharField(max_length=255, blank=True, verbose_name="Sous-titre")
    description = models.TextField(blank=True, verbose_name="Description")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Button 1
    # --------------------------------------------------------------------------
    status_btn_1 = models.BooleanField(default=True, verbose_name="Bouton 1 actif")
    link_btn_1   = models.CharField(max_length=500, blank=True, verbose_name="Lien bouton 1")
    text_btn_1   = models.CharField(max_length=100, blank=True, verbose_name="Texte bouton 1")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Button 2
    # --------------------------------------------------------------------------
    status_btn_2 = models.BooleanField(default=True, verbose_name="Bouton 2 actif")
    link_btn_2   = models.CharField(max_length=500, blank=True, verbose_name="Lien bouton 2")
    text_btn_2   = models.CharField(max_length=100, blank=True, verbose_name="Texte bouton 2")
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Meta
    # --------------------------------------------------------------------------
    class Meta:
        verbose_name = "Hero"
        verbose_name_plural = "Hero"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(singleton_key=1),
                name="hero_singleton_key_must_be_one",
            ),
        ]
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Load Method
    # --------------------------------------------------------------------------
    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(
            singleton_key=1,
            defaults={"section": SectionSetting.objects.get(key=SectionType.HERO)},
        )
        return obj
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # Validation
    # --------------------------------------------------------------------------
    def clean(self):
        super().clean()
        # Ensure the parent section is really the 'hero' section
        if self.section_id and self.section.key != SectionType.HERO:
            raise ValidationError({"section": "La section parente doit avoir la clé 'hero'."})

        # Button 1: if active, text and link are required
        if self.status_btn_1 and (not self.text_btn_1 or not self.link_btn_1):
            raise ValidationError({"text_button_1": "Le texte et le lien sont requis si le bouton 1 est actif."})

        # Button 2: if active, text and link are required
        if self.status_btn_2 and (not self.text_btn_2 or not self.link_btn_2):
            raise ValidationError({"text_button_2": "Le texte et le lien sont requis si le bouton 2 est actif."})
    # --------------------------------------------------------------------------

    # --------------------------------------------------------------------------
    # String Representation
    # --------------------------------------------------------------------------
    def __str__(self):
        return self.title or "Hero"      
    # --------------------------------------------------------------------------
# ==============================================================================