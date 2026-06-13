from django.shortcuts import render
from django.views.generic import TemplateView

class indexview(TemplateView):
    template_name="index.html"

class aboutview(TemplateView):
    template_name="about.html"

class contactview(TemplateView):
    template_name="contact.html"

class gallerysingleview(TemplateView):
    template_name="gallery_single.html"

class galleryview(TemplateView):
    template_name="gallery.html"

class servicesview(TemplateView):
    template_name="services.html"

class starterpageview(TemplateView):
    template_name="stater-page.html"

# Create your views here.
