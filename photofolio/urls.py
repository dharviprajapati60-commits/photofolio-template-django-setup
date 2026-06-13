"""
URL configuration for photofolio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from website.views import indexview,aboutview,contactview,gallerysingleview,galleryview,servicesview,starterpageview


urlpatterns = [
    path('admin/', admin.site.urls),
    path("",indexview.as_view(),name="index"),
    path("about/",aboutview.as_view(),name="about"),
    path("contact/",contactview.as_view(),name="contact"),
    path("gallery-single/",gallerysingleview.as_view(),name="gallery-single"),
    path("gallery/",galleryview.as_view(),name="gallery"),
    path("services/",servicesview.as_view(),name="services"),
    path("starter-page/",starterpageview.as_view(),name="starter-page")
]
