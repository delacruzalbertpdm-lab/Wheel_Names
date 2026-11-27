from django.urls import path
from core.views import (
    DashboardSummaryView,
    CompanyListCreateView,
    CompanyDetailView,
    ParticipantListCreateView,
    ParticipantDetailView,
    ParticipantImportView,
    ParticipantResetEligibilityView,
    ParticipantToggleAttendanceView,
    ParticipantBulkAttendanceView,
    ParticipantSeedSampleView,
    ParticipantBulkDeleteView,
    DrawExecuteView,
    DrawHistoryListView,
    DrawHistoryDetailView,
    DrawHistoryClearView,
)

urlpatterns = [
    # Dashboard
    path('dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard-summary'),

    # Company Management
    path('companies/', CompanyListCreateView.as_view(), name='company-list-create'),
    path('companies/<uuid:pk>/', CompanyDetailView.as_view(), name='company-detail'),

    # Participants CRUD & Management
    path('participants/', ParticipantListCreateView.as_view(), name='participant-list-create'),
    path('participants/import/', ParticipantImportView.as_view(), name='participant-import'),
    path('participants/reset-eligibility/', ParticipantResetEligibilityView.as_view(), name='participant-reset-eligibility'),
    path('participants/bulk-attendance/', ParticipantBulkAttendanceView.as_view(), name='participant-bulk-attendance'),
    path('participants/seed-sample/', ParticipantSeedSampleView.as_view(), name='participant-seed-sample'),
    path('participants/bulk-delete/', ParticipantBulkDeleteView.as_view(), name='participant-bulk-delete'),
    path('participants/<uuid:pk>/toggle-attendance/', ParticipantToggleAttendanceView.as_view(), name='participant-toggle-attendance'),
    path('participants/<uuid:pk>/', ParticipantDetailView.as_view(), name='participant-detail'),

    # Random Selection & Draw History
    path('draws/execute/', DrawExecuteView.as_view(), name='draw-execute'),
    path('draws/clear/', DrawHistoryClearView.as_view(), name='draw-history-clear'),
    path('draws/<uuid:pk>/', DrawHistoryDetailView.as_view(), name='draw-history-detail'),
    path('draws/', DrawHistoryListView.as_view(), name='draw-history-list'),
]

