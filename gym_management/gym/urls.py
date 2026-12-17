from django.urls import path

from .views import (
    MemberCreateView,
    MemberDeleteView,
    MemberListView,
    MemberUpdateView,
    MembershipCreateView,
    MembershipDeleteView,
    MembershipListView,
    MembershipUpdateView,
)

app_name = "gym"

urlpatterns = [
    path("", MemberListView.as_view(), name="member-list"),
    path("members/add/", MemberCreateView.as_view(), name="member-add"),
    path("members/<int:pk>/edit/", MemberUpdateView.as_view(), name="member-edit"),
    path("members/<int:pk>/delete/", MemberDeleteView.as_view(), name="member-delete"),
    path("memberships/", MembershipListView.as_view(), name="membership-list"),
    path("memberships/add/", MembershipCreateView.as_view(), name="membership-add"),
    path(
        "memberships/<int:pk>/edit/",
        MembershipUpdateView.as_view(),
        name="membership-edit",
    ),
    path(
        "memberships/<int:pk>/delete/",
        MembershipDeleteView.as_view(),
        name="membership-delete",
    ),
]