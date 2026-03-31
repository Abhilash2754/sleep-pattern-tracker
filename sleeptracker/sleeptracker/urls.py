from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),   # ✅ ADD THIS

    path('', include('nidraveda.urls')),  # ✅ Include your app urls
]