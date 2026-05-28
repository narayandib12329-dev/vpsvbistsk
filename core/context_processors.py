from .models import AdmissionPopup, SiteConfiguration, HeaderMenu, SocialLink

def admission_popup(request):
    popup = AdmissionPopup.objects.filter(is_active=True).first()
    return {'admission_popup': popup}

def site_settings(request):
    config = SiteConfiguration.objects.first()
    menu_items = HeaderMenu.objects.filter(is_active=True).order_by('order')
    social_links = SocialLink.objects.filter(is_active=True).order_by('order')
    return {
        'site_config': config,
        'header_menu': menu_items,
        'social_links': social_links
    }
