"""
URL configuration for RH project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from Employees.views import *
from user.views import *
from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r'departement', DepartementViewSet)
router.register(r'jobCategorie',JobCategoriesViewSet)
router.register(r'experience', ExperienceViewSet)
router.register(r'employee', EmployeeViewSet)
router.register(r'academicCurriculum', AcademicCurriculumViewSet)





urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/',include((router.urls, 'Employees'), namespace='Employees')),
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', CustomAuthToken.as_view(), name='login'),
    path('api/logout/', LogoutView.as_view(), name='logout'),
]  # No public employee media route.
