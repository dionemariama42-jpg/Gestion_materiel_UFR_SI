from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/',     admin.site.urls),
    path('auth/',      include('utilisateurs.urls')),
    path('materiels/', include('materiels.urls')),  # ✅ Remis
    path('emprunts/',  include('emprunts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('chatbot/',   include('chatbot.urls')),
    path('chat/',      lambda request: redirect('chatbot:chat_page')),
    path('', TemplateView.as_view(template_name='chatbot/accueil.html'), name='accueil'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
