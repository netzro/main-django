
# urls.py
from django.urls import path
from . import views

app_name = 'nl_scraper_app'

urlpatterns = [
    path('', views.TopicListView.as_view(), name='topic_list'),
    path('scrape/', views.scrape_now, name='scrape_now'),
    path('topic/<str:topic_id>/', views.topic_detail, name='topic_detail'),
]

