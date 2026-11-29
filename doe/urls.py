from django.urls import path

from . import views


urlpatterns = [
    path("health/", views.health, name="health"),
    path("auth/csrf/", views.auth_csrf, name="auth-csrf"),
    path("auth/me/", views.auth_me, name="auth-me"),
    path("auth/login/", views.auth_login, name="auth-login"),
    path("auth/logout/", views.auth_logout, name="auth-logout"),
    path("auth/providers/", views.auth_providers, name="auth-providers"),
    path("auth/google/login/", views.google_login, name="google-login"),
    path("auth/google/callback/", views.google_callback, name="google-callback"),
    path("feedback/", views.feedback, name="feedback"),
    path("feedback/<int:feedback_id>/attachment/", views.feedback_attachment, name="feedback-attachment"),
    path("projects/", views.projects, name="projects"),
    path("analytics/events/", views.analytics_event, name="analytics-event"),
    path("projects/<int:project_id>/", views.project_detail, name="project-detail"),
    path("projects/<int:project_id>/design/", views.create_design, name="create-design"),
    path("projects/<int:project_id>/settings/", views.update_experiment_settings, name="update-experiment-settings"),
    path(
        "projects/<int:project_id>/duplicate/",
        views.duplicate_project,
        name="duplicate-project",
    ),
    path(
        "projects/<int:project_id>/design.csv/",
        views.download_design_csv,
        name="download-design-csv",
    ),
    path(
        "projects/<int:project_id>/report.pdf/",
        views.download_report_pdf,
        name="download-report-pdf",
    ),
    path(
        "projects/<int:project_id>/results/",
        views.create_or_update_result,
        name="create-or-update-result",
    ),
    path(
        "projects/<int:project_id>/result-history/",
        views.result_history,
        name="result-history",
    ),
    path("projects/<int:project_id>/surface/", views.surface, name="surface"),
    path("projects/<int:project_id>/report/", views.report, name="report"),
]
