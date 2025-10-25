from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # 👇 THIS is what maps /api/register/
    path('api/', include('adminpanel.api_urls')),

    path('adminpanel/', include('adminpanel.urls')),
    path('api/usermanagement/', include('usermanagement.urls')),
    path("api/eligibility/", include("eligibility_determination.urls")),
    path("api/benefits/", include("benefits.urls")),


]

