from django.contrib import admin
from .models import Notice, Event, Gallery, GalleryCategory, Facility, ContactMessage, AdmissionInquiry, GeneralInfo, DisclosureDoc, TeachingStaff, Teacher, Slider, CareerVacancy, KindergartenFacility, SpecialProgram, AdmissionPopup, AboutPage, AcademicsPage, SiteLoader, JobApplication, QuickLink, Syllabus, Download, ChairmanMessage, PrincipalMessage, SiteConfiguration, HeaderMenu, SocialLink

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_posted', 'is_active')
    list_filter = ('is_active', 'date_posted')
    search_fields = ('title', 'content_text')

@admin.register(QuickLink)
class QuickLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'target', 'order', 'is_active')
    list_editable = ('target', 'order', 'is_active')
    search_fields = ('title', 'url')
    ordering = ('order',)

@admin.register(Syllabus)
class SyllabusAdmin(admin.ModelAdmin):
    list_display = ('class_name', 'academic_year', 'uploaded_at')
    list_filter = ('class_name', 'academic_year')
    search_fields = ('class_name',)
    exclude = ('subject',)

@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
    list_filter = ('date',)
    search_fields = ('title', 'description')

@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ('__str__',)

    def has_add_permission(self, request):
        # Allow only one instance
        if self.model.objects.exists():
            return False
        return True

@admin.register(SiteLoader)
class SiteLoaderAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'is_active')
    list_editable = ('is_active',)

    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return True

@admin.register(AcademicsPage)
class AcademicsPageAdmin(admin.ModelAdmin):
    list_display = ('__str__',)

    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return True
@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'category')
    list_filter = ('category',)
    search_fields = ('title',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'submitted_at')
    list_filter = ('submitted_at',)
    search_fields = ('name', 'email', 'message')

import csv
import openpyxl
from io import BytesIO
from django.http import HttpResponse

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

@admin.action(description="Export Selected to CSV")
def export_as_csv(modeladmin, request, queryset):
    meta = modeladmin.model._meta
    field_names = [field.name for field in meta.fields]

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename={meta}.csv'
    writer = csv.writer(response)

    writer.writerow(field_names)
    for obj in queryset:
        row = writer.writerow([getattr(obj, field) for field in field_names])

    return response

@admin.action(description="Export Selected to Excel")
def export_as_excel(modeladmin, request, queryset):
    meta = modeladmin.model._meta
    field_names = [field.name for field in meta.fields]

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename={meta}.xlsx'
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(field_names)

    for obj in queryset:
        row = [str(getattr(obj, field)) for field in field_names]
        ws.append(row)

    wb.save(response)
    return response

@admin.action(description="Export Selected to PDF")
def export_as_pdf(modeladmin, request, queryset):
    meta = modeladmin.model._meta
    
    # We'll just export a few important fields to fit the PDF
    field_names = ['student_name', 'parent_name', 'phone', 'email', 'class_applying_for']
    
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename={meta}.pdf'

    buffer = BytesIO()
    pdf = SimpleDocTemplate(buffer, pagesize=letter)
    
    data = [field_names]
    for obj in queryset:
        data.append([str(getattr(obj, field)) for field in field_names])
        
    table = Table(data)
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
    ])
    table.setStyle(style)
    
    pdf.build([table])
    response.write(buffer.getvalue())
    buffer.close()
    return response

@admin.register(AdmissionInquiry)
class AdmissionInquiryAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'class_applying_for', 'phone', 'submitted_at')
    list_filter = ('class_applying_for', 'submitted_at')
    search_fields = ('student_name', 'parent_name', 'email', 'phone')
    actions = [export_as_csv, export_as_excel, export_as_pdf]

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')

@admin.register(GeneralInfo)
class GeneralInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'detail', 'category', 'order')
    list_filter = ('category',)
    list_editable = ('detail', 'order')
    ordering = ('category', 'order')

@admin.register(DisclosureDoc)
class DisclosureDocAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'order')
    list_filter = ('category',)
    list_editable = ('order',)
    ordering = ('category', 'order')

@admin.register(TeachingStaff)
class TeachingStaffAdmin(admin.ModelAdmin):
    list_display = ('name', 'strength', 'qualification', 'order')
    list_editable = ('strength', 'qualification', 'order')
    ordering = ('order',)

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'staff_category', 'qualification')
    list_filter = ('staff_category',)
    search_fields = ('name', 'qualification')

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_outline_button')
    list_editable = ('order', 'is_outline_button')
    ordering = ('order',)

@admin.register(CareerVacancy)
class CareerVacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'posted_on', 'order')
    list_filter = ('is_active',)
    list_editable = ('is_active', 'order')
    search_fields = ('title', 'description', 'qualifications')

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'email', 'phone', 'applied_at')
    list_filter = ('position', 'applied_at')
    search_fields = ('name', 'email', 'phone', 'position')
    actions = [export_as_csv, export_as_excel]

@admin.register(KindergartenFacility)
class KindergartenFacilityAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active')
    list_editable = ('is_active',)

@admin.register(SpecialProgram)
class SpecialProgramAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)

@admin.register(AdmissionPopup)
class AdmissionPopupAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)

@admin.register(ChairmanMessage)
class ChairmanMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation', 'is_active')
    list_editable = ('is_active',)

    def has_add_permission(self, request):
        # Allow only one instance
        if self.model.objects.exists():
            return False
        return True

@admin.register(PrincipalMessage)
class PrincipalMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation', 'is_active')
    list_editable = ('is_active',)

    def has_add_permission(self, request):
        # Allow only one instance
        if self.model.objects.exists():
            return False
        return True

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    readonly_fields = ('logo_preview',)
    
    def logo_preview(self, obj):
        from django.utils.html import format_html
        if obj.get_logo:
            return format_html('<img src="{}" style="max-height: 100px; width: auto; background: #eee; padding: 5px; border-radius: 4px;" />', obj.get_logo)
        return "No logo uploaded"
    
    logo_preview.short_description = 'Current Logo Preview'

    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return True

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(HeaderMenu)
class HeaderMenuAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_class', 'url', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)