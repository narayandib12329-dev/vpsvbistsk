from django.db import models

class Notice(models.Model):
    title = models.CharField(max_length=200)
    content_text = models.TextField(blank=True, null=True)
    content_file = models.FileField(upload_to='notices/', blank=True, null=True)
    date_posted = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    date = models.DateField()

    def __str__(self):
        return self.title

class GalleryCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    class Meta:
        verbose_name = 'Gallery Event / Album'
        verbose_name_plural = 'Gallery Events / Albums'
        
    def __str__(self):
        return self.name

    @property
    def get_cover_image(self):
        first_image = self.images.first()
        if first_image:
            return first_image.get_image
        return "/static/img/placeholder.jpg"

class Gallery(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    category = models.ForeignKey(GalleryCategory, on_delete=models.CASCADE, related_name='images', null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Gallery'

    def __str__(self):
        return self.title
        
    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"

class AdmissionInquiry(models.Model):
    student_name = models.CharField(max_length=100)
    parent_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    class_applying_for = models.CharField(max_length=50)
    previous_school = models.CharField(max_length=200, blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Admission Inquiries'

    def __str__(self):
        return f"Inquiry for {self.student_name}"

class Facility(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads take priority.")
    icon_class = models.CharField(max_length=100, default='fas fa-building', help_text="FontAwesome icon class (e.g., 'fas fa-chalkboard')")

    class Meta:
        verbose_name_plural = 'Facilities'

    def __str__(self):
        return self.title

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or "https://images.unsplash.com/photo-1555854877-bab0e564b8d5?q=80&w=1469&auto=format&fit=crop"

class GeneralInfo(models.Model):
    CATEGORY_CHOICES = (
        ('A', 'General Information'),
        ('E', 'School Infrastructure'),
    )
    category = models.CharField(max_length=1, choices=CATEGORY_CHOICES, default='A')
    name = models.CharField(max_length=255)
    detail = models.CharField(max_length=500)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['category', 'order']
        verbose_name_plural = 'General Information'

    def __str__(self):
        return f"{self.get_category_display()} - {self.name}"

class DisclosureDoc(models.Model):
    CATEGORY_CHOICES = (
        ('B', 'Documents and Information'),
        ('C', 'Result and Academics'),
    )
    category = models.CharField(max_length=1, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=300)
    document = models.FileField(upload_to='disclosures/', blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Disclosure Documents'

    def __str__(self):
        return self.title

class TeachingStaff(models.Model):
    name = models.CharField(max_length=200, verbose_name="Name")
    strength = models.CharField(max_length=100, verbose_name="Number/Strength", blank=True, null=True, help_text="Will be auto-calculated if teachers are added.")
    qualification = models.CharField(max_length=300, verbose_name="Qualification", blank=True, null=True, help_text="Will be replaced by a link if teachers are added.")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Teaching Staff'

    def __str__(self):
        return self.name

class SiteConfiguration(models.Model):
    school_name = models.CharField(max_length=255, default="Vidya Bharati International School Tinsukia")
    slogan = models.CharField(max_length=255, default="An English Medium Co-ed. Sr. Secondary School")
    logo = models.ImageField(upload_to='settings/', blank=True, null=True)
    logo_url = models.URLField(max_length=500, blank=True, null=True, help_text="External logo URL. Local upload takes priority.")
    favicon = models.ImageField(upload_to='settings/', blank=True, null=True)
    
    # Contact info for footer/topbar
    address = models.TextField(default="Village Ahukhat, Near Dangaria Baba Mandir, Balugada P.O-Hukanpukhuri, Tinsukia -786146 Assam.")
    phone = models.CharField(max_length=100, default="0374-2910141 | (+91) 8099525547")
    email = models.EmailField(default="vbistsk@gmail.com")
    whatsapp_number = models.CharField(max_length=20, default="918099525547")
    is_whatsapp_enabled = models.BooleanField(default=True, help_text="Show WhatsApp floating button and footer link")
    whatsapp_message = models.CharField(max_length=200, default="Hello, I want to inquire about Vidya Bharati International School.", help_text="Pre-filled message when someone clicks the WhatsApp link")

    affiliation_no = models.CharField(max_length=50, default="230330")
    school_code = models.CharField(max_length=50, default="35622")
    current_academic_session = models.CharField(max_length=20, default="2025-2026", help_text="Current academic session (e.g. 2025-2026)")

    class Meta:
        verbose_name = 'Site Configuration'
        verbose_name_plural = 'Site Configuration'

    def __str__(self):
        return "Site Configuration"

    @property
    def get_logo(self):
        if self.logo:
            return self.logo.url
        return self.logo_url or "/static/img/logo.png"

class Teacher(models.Model):
    staff_category = models.ForeignKey(TeachingStaff, on_delete=models.CASCADE, related_name='teachers')
    name = models.CharField(max_length=200)
    qualification = models.CharField(max_length=300)

    class Meta:
        ordering = ['staff_category', 'name']

    def __str__(self):
        return f"{self.name} ({self.staff_category.name})"

class Slider(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    image = models.ImageField(upload_to='sliders/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'image' will take priority.")
    button_text = models.CharField(max_length=100, blank=True, null=True)
    button_link = models.CharField(max_length=200, blank=True, null=True, help_text="e.g., /admission/ or https://google.com")
    is_outline_button = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
        
    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

class CareerVacancy(models.Model):
    title = models.CharField(max_length=200, help_text="e.g. PGT Mathematics")
    description = models.TextField(help_text="Job description and roles")
    qualifications = models.TextField(help_text="Required qualifications and experience", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    posted_on = models.DateTimeField(auto_now_add=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-posted_on']
        verbose_name_plural = 'Career Vacancies'

    def __str__(self):
        return self.title

class JobApplication(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    position = models.CharField(max_length=200, help_text="Position applying for")
    resume = models.FileField(upload_to='resumes/', help_text="Upload PDF or DOCX resume")
    message = models.TextField(blank=True, null=True, help_text="Optional cover letter message")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.name} - {self.position}"

class KindergartenFacility(models.Model):
    title = models.CharField(max_length=200, default="Kindergarten Kids Facility")
    subtitle = models.CharField(max_length=200, default="A Home Away From Home")
    description = models.TextField()
    image = models.ImageField(upload_to='kindergarten/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'image' will take priority.")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Kindergarten Facilities'

    def __str__(self):
        return self.title
        
    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

class SpecialProgram(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='special_programs/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'image' will take priority.")
    button_text = models.CharField(max_length=100, default="Learn More")
    button_link = models.CharField(max_length=200, default="academics", help_text="URL or route name")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
        
    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

class AdmissionPopup(models.Model):
    title = models.CharField(max_length=200, default="Admissions Open 2026-27")
    description = models.TextField(default="Enroll your child now for Academic Session 2026-27. Limited seats available!")
    image = models.ImageField(upload_to='popup/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="External image URL. Local upload takes priority.")
    button_text = models.CharField(max_length=100, default="Apply Now")
    button_link = models.CharField(max_length=200, default="/admission/")
    is_active = models.BooleanField(default=True, help_text="Uncheck to hide the popup from the website.")

    class Meta:
        verbose_name_plural = 'Admission Popups'

    def __str__(self):
        status = "Active" if self.is_active else "Hidden"
        return f"{self.title} ({status})"

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

class AboutPage(models.Model):
    # Introduction Section
    intro_image = models.ImageField(upload_to='about/', blank=True, null=True)
    intro_image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'intro_image' will take priority.")
    years_of_excellence = models.CharField(max_length=50, default="30+ Years")
    intro_title = models.CharField(max_length=200, default="Vidya Bharati International School")
    intro_desc_1 = models.TextField(default="Located in the serene surroundings of Village Ahukhat, Near Dangaria Baba Mandir, Balugada P.O-Hukanpukhuri, Tinsukia -786146 Assam, our institution stands as a lighthouse of knowledge and character building.")
    intro_desc_2 = models.TextField(default="We believe that education goes beyond textbooks. Rooted deeply in the CBSE curriculum while embracing the NEP 2020 guidelines, we are dedicated to forging individuals who are not only academically proficient but also ethically sound.")
    
    # Quote Section
    quote_text = models.TextField(default='"Every individual is not only flesh & bones but also a spirit"')
    quote_author = models.CharField(max_length=100, default="- Our Guiding Philosophy")

    # Vision Section
    vision_title = models.CharField(max_length=100, default="Our Vision")
    vision_desc = models.TextField(default="To emerge as a premier educational institution that nurtures holistic leaders capable of making a positive impact on the world, deeply rooted in Indian culture yet global in perspective.")

    # Mission Section
    mission_title = models.CharField(max_length=100, default="Our Mission")
    mission_desc = models.TextField(default="To foster a vibrant learning environment that promotes critical thinking, ethical integrity, and academic rigor, ensuring every child achieves their highest potential across all dimensions.")

    class Meta:
        verbose_name_plural = 'About Page Content'

    def __str__(self):
        return "About Page Content Configuration"
        
    @property
    def get_image(self):
        if self.intro_image:
            return self.intro_image.url
        return self.intro_image_url or ""

class AcademicsPage(models.Model):
    # Main Introduction
    intro_heading = models.CharField(max_length=200, default="Shaping the Leaders of Tomorrow")
    intro_desc_1 = models.TextField(default="Vidya Bharati International School follows a rigorous structural curriculum designed to challenge students intellectually while nurturing their innate talents.")
    intro_desc_2 = models.TextField(default="Guided by the latest National Education Policy (NEP 2020), our curriculum focuses on foundational literacy, multidisciplinary learning, critical thinking, and a reduction in rote methodology.")
    
    # Academic Structure Descriptions
    structure_nursery = models.TextField(default="Focus on foundational literacy, numeracy, and play-based learning to stimulate early cognitive development.")
    structure_primary = models.TextField(default="Interactive and experiential learning focusing on environmental awareness, language, and core mathematics concepts.")
    structure_middle = models.TextField(default="Introduction to structured subjects: Sciences, Social Studies, Mathematics, and diverse vernacular languages.")
    structure_secondary = models.TextField(default="Comprehensive board preparation. For Class XI and XII, varied streams are offered.")

    # Sidebar: Streams
    stream_1 = models.CharField(max_length=100, default="Science")
    stream_2 = models.CharField(max_length=100, default="Commerce")
    stream_3 = models.CharField(max_length=100, default="Humanities / Arts")

    # Sidebar: NEP Features
    nep_feature_1 = models.CharField(max_length=200, default="Interdisciplinary approach")
    nep_feature_2 = models.CharField(max_length=200, default="Skill-based learning")
    nep_feature_3 = models.CharField(max_length=200, default="Digital & Coding foundation")
    nep_feature_4 = models.CharField(max_length=200, default="Flexible assessments")

    class Meta:
        verbose_name_plural = 'Academics Page Content'

    def __str__(self):
        return "Academics Page Configuration"

class SiteLoader(models.Model):
    is_active = models.BooleanField(default=True, help_text="Toggle this to turn the startup loader ON or OFF globally.")
    loader_image = models.ImageField(upload_to='loader/', blank=True, null=True, help_text="Upload a custom logo or GIF for the loader.")
    loader_image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Alternatively, use an external image URL.")

    class Meta:
        verbose_name_plural = 'Site Loader Settings'

    def __str__(self):
        status = "ON" if self.is_active else "OFF"
        return f"Global Loader Settings ({status})"

    @property
    def get_image(self):
        if self.loader_image:
            return self.loader_image.url
        return self.loader_image_url or ""

class QuickLink(models.Model):
    TARGET_CHOICES = [
        ('_self', 'Same Window (_self)'),
        ('_blank', 'New Window (_blank)'),
        ('_parent', 'Parent Frame (_parent)'),
        ('_top', 'Top Frame (_top)'),
    ]
    title = models.CharField(max_length=100, help_text="e.g. Syllabus, Career, Download")
    url = models.CharField(max_length=255, help_text="e.g. /career/ or https://example.com/file.pdf")
    icon = models.CharField(max_length=100, default="fas fa-link", help_text="FontAwesome icon class, e.g. fas fa-download")
    target = models.CharField(max_length=10, choices=TARGET_CHOICES, default='_self', help_text="Where to open the link")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Quick Links'

    def __str__(self):
        return self.title

class Syllabus(models.Model):
    class_name = models.CharField("Class/Grade", max_length=50, help_text="e.g. Class I, Class II, Nursery")
    subject = models.CharField(max_length=100, blank=True, default='')
    academic_year = models.CharField(max_length=20, default="2025-2026")
    file = models.FileField(upload_to='syllabus/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['class_name', 'subject']
        verbose_name_plural = 'Syllabi'

    def __str__(self):
        return f"{self.class_name} - {self.subject} ({self.academic_year})"

class Download(models.Model):
    title = models.CharField(max_length=200, help_text="e.g. Admission Form, School Prospectus")
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='downloads/', blank=True, null=True, help_text="Upload a PDF or document file.")
    external_url = models.URLField(max_length=500, blank=True, null=True, help_text="Provide an external web link if there is no file to upload.")
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title

    @property
    def get_link(self):
        if self.file:
            return self.file.url
        return self.external_url or "#"

class ChairmanMessage(models.Model):
    name = models.CharField(max_length=200, default="Shri. Jagdish Gupta", help_text="Chairman's full name")
    designation = models.CharField(max_length=200, default="Chairman, VBIS Tinsukia", help_text="e.g. Chairman, VBIS Tinsukia")
    heading = models.CharField(max_length=200, default="Empowering the Next Generation")
    message = models.TextField(default="Our vision is to cultivate an environment where traditional values meet modern educational practices. We believe in providing the necessary infrastructure and resources to ensure our students excel in every sphere of life.")
    photo = models.ImageField(upload_to='chairman/', blank=True, null=True)
    photo_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'photo' will take priority.")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Chairman Messages'

    def __str__(self):
        return f"Chairman Message - {self.name}"

    @property
    def get_image(self):
        if self.photo:
            return self.photo.url
        return self.photo_url or ""

class SocialLink(models.Model):
    platform = models.CharField(max_length=100, help_text="e.g. Facebook, Instagram")
    url = models.URLField(max_length=500)
    icon_class = models.CharField(max_length=100, help_text="FontAwesome icon class (e.g. fab fa-facebook-f)")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Social Link'
        verbose_name_plural = 'Social Links'

    def __str__(self):
        return self.platform

class HeaderMenu(models.Model):
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=200, help_text="e.g. /about/ or named URL like 'about'")
    icon_class = models.CharField(max_length=100, default="fas fa-link", help_text="FontAwesome icon (e.g. fas fa-home)")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Header Menu Item'
        verbose_name_plural = 'Header Menu Items'

    def __str__(self):
        return self.title

class PrincipalMessage(models.Model):
    name = models.CharField(max_length=200, default="Shri. R.R. Prasad", help_text="Principal's full name")
    designation = models.CharField(max_length=200, default="Principal, VBIS Tinsukia", help_text="e.g. Principal, VBIS Tinsukia")
    heading = models.CharField(max_length=200, default="Nurturing Minds, Shaping Futures")
    message = models.TextField(default="Education is not preparation for life; education is life itself. At VBIS Tinsukia, we are committed to providing a stimulating learning environment that encourages curiosity, critical thinking, and a lifelong love for learning.")
    extra_message = models.TextField(blank=True, null=True, default="We strive to instill values that will guide our students through life. Our dedicated faculty ensures that every child receives the attention they need to flourish academically and personally.", help_text="Optional second paragraph below the quote.")
    photo = models.ImageField(upload_to='principal/', blank=True, null=True)
    photo_url = models.URLField(max_length=500, blank=True, null=True, help_text="Use this for external images. Local uploads using 'photo' will take priority.")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Principal Messages'

    def __str__(self):
        return f"Principal Message - {self.name}"

    @property
    def get_image(self):
        if self.photo:
            return self.photo.url
        return self.photo_url or ""

