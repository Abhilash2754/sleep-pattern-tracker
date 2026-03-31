from django.urls import path
import nidraveda.views

urlpatterns = [
    path('', nidraveda.views.landing, name='landing'),
    path('login/', nidraveda.views.login_view, name='login'),
    path('register/', nidraveda.views.register_view, name='register'),
    path('entry/', nidraveda.views.sleep_entry, name='sleep_entry'),
    path('history/', nidraveda.views.history, name='history'),
    path('about/', nidraveda.views.about, name='about'),
    path('result/<int:entry_id>/', nidraveda.views.result, name='result'),
]