from django.db import models

# Create your models here.


class About(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=150, help_text="e.g., ICT Support Engineer & Django Developer")
    location = models.CharField(max_length=150)
    bio = models.TextField(help_text="Use <br> or \\n for line breaks")
    photo = models.ImageField(upload_to='about/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "About Me"
     

class Experience(models.Model):  
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if currently working")
    description = models.TextField(help_text="Use \\n for bullet points")
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['-start_date']
        verbose_name = "Work Experience"
        verbose_name_plural = "Work Experiences"

    def __str__(self):
        return f"{self.role} at {self.company}"

class Education(models.Model):  # 🔹 NEW
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    grade = models.CharField(max_length=100, blank=True)
    coursework = models.CharField(max_length=300, blank=True, help_text="Comma-separated tags")
    start_year = models.PositiveSmallIntegerField(blank=True, null=True)
    end_year = models.PositiveSmallIntegerField(blank=True, null=True)

    class Meta:
        ordering = ['-end_year']
        verbose_name = "Education"
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} - {self.institution}"

class SkillCategory(models.Model):  
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, help_text="Emoji or FontAwesome class")

    class Meta:
        verbose_name = "Skill Category"
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.name

class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    description = models.TextField()
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated, e.g., Windows, Hardware, Firmware")

    class Meta:
        ordering = ['category', 'name']
        verbose_name = "Skill"
        verbose_name_plural = "Skills"

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated: Python, Featured, Public, Forked")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def __str__(self):
        return self.title

class Certificate(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True, help_text="e.g., Microsoft Office Suite... · 2020")
    year = models.PositiveSmallIntegerField(blank=True, null=True)
    credential_url = models.URLField(blank=True, null=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Emoji for frontend display")
    image = models.ImageField(upload_to='certificates/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-year', '-created_at']
        verbose_name = "Certificate"
        verbose_name_plural = "Certificates"

    def __str__(self):
        return f"{self.title} ({self.year})" if self.year else self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"Message from {self.name} ({self.email})"