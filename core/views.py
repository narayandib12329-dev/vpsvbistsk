from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from .models import Notice, Event, Gallery, GalleryCategory, Facility, ContactMessage, AdmissionInquiry, GeneralInfo, DisclosureDoc, TeachingStaff, Teacher, Slider, CareerVacancy, KindergartenFacility, SpecialProgram, AboutPage, AcademicsPage, SiteLoader, JobApplication, QuickLink, Syllabus, Download, ChairmanMessage, PrincipalMessage

def home(request):
    notices = Notice.objects.filter(is_active=True).order_by('-date_posted')[:5]
    events = Event.objects.all().order_by('-date')[:3]
    sliders = Slider.objects.all().order_by('order')
    kindergarten = KindergartenFacility.objects.filter(is_active=True).first()
    special_programs = SpecialProgram.objects.filter(is_active=True).order_by('order')
    site_loader = SiteLoader.objects.filter(is_active=True).first()
    quick_links = QuickLink.objects.filter(is_active=True).order_by('order')
    chairman = ChairmanMessage.objects.filter(is_active=True).first()
    return render(request, 'core/home.html', {
        'notices': notices, 
        'events': events, 
        'sliders': sliders, 
        'kindergarten': kindergarten,
        'special_programs': special_programs,
        'site_loader': site_loader,
        'quick_links': quick_links,
        'chairman': chairman,
    })

def about(request):
    about_content = AboutPage.objects.first()
    return render(request, 'core/about.html', {'about': about_content})

def academics(request):
    academics_content = AcademicsPage.objects.first()
    return render(request, 'core/academics.html', {'academics': academics_content})

def facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'core/facilities.html', {'facilities': facilities})

def syllabus(request):
    syllabi = Syllabus.objects.all().order_by('class_name', 'subject')
    return render(request, 'core/syllabus.html', {'syllabi': syllabi})

def downloads(request):
    files = Download.objects.filter(is_active=True).order_by('-uploaded_at')
    return render(request, 'core/downloads.html', {'files': files})

def gallery(request):
    albums = GalleryCategory.objects.all()
    return render(request, 'core/gallery.html', {'albums': albums})

def gallery_album(request, pk):
    album = get_object_or_404(GalleryCategory, pk=pk)
    images = album.images.all()
    return render(request, 'core/gallery_album.html', {'album': album, 'images': images})

def admission(request):
    if request.method == 'POST':
        student_name = request.POST.get('student_name')
        parent_name = request.POST.get('parent_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        class_applying_for = request.POST.get('class_applying_for')
        previous_school = request.POST.get('previous_school')
        
        AdmissionInquiry.objects.create(
            student_name=student_name,
            parent_name=parent_name,
            email=email,
            phone=phone,
            class_applying_for=class_applying_for,
            previous_school=previous_school
        )
        messages.success(request, 'Thank you for your enquiry. We will get back to you soon.')
        return redirect('admission')

    return render(request, 'core/admission.html')

def notices(request):
    all_notices = Notice.objects.filter(is_active=True).order_by('-date_posted')
    return render(request, 'core/notices.html', {'notices': all_notices})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'message': 'Thank you for your enquiry. We will get back to you soon.'})
        messages.success(request, 'Thank you for your enquiry. We will get back to you soon.')
        return redirect('contact')
        
    return render(request, 'core/contact.html')

def mandatory_disclosure(request):
    general_info = GeneralInfo.objects.filter(category='A')
    staff_info = TeachingStaff.objects.all()
    infrastructure_info = GeneralInfo.objects.filter(category='E')
    docs_b = DisclosureDoc.objects.filter(category='B')
    docs_c = DisclosureDoc.objects.filter(category='C')
    total_teachers_count = Teacher.objects.count()
    
    # If empty (no data entered yet), we can still pass empty querysets to template.
    context = {
        'general_info': general_info,
        'staff_info': staff_info,
        'infrastructure_info': infrastructure_info,
        'docs_b': docs_b,
        'docs_c': docs_c,
        'total_teachers_count': total_teachers_count
    }
    return render(request, 'core/mandatory_disclosure.html', context)

def staff_list(request, category_id):
    staff_category = get_object_or_404(TeachingStaff, id=category_id)
    teachers = Teacher.objects.filter(staff_category=staff_category)
    return render(request, 'core/staff_list.html', {'category': staff_category, 'teachers': teachers})

def career(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        position = request.POST.get('position')
        message = request.POST.get('message')
        resume = request.FILES.get('resume')
        
        JobApplication.objects.create(
            name=name,
            email=email,
            phone=phone,
            position=position,
            message=message,
            resume=resume
        )
        
        messages.success(request, 'Thank you for your application. We will review your profile and get back to you.')
        return redirect('career')
    
    vacancies = CareerVacancy.objects.filter(is_active=True)
    return render(request, 'core/career.html', {'vacancies': vacancies})

