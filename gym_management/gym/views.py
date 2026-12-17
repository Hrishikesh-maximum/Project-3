from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import Members, Membership


class MemberListView(ListView):
    model = Members
    template_name = "gym_list.html"
    context_object_name = "members"
    paginate_by = 20


class MemberCreateView(CreateView):
    model = Members
    fields = ["name", "age", "city", "membership"]
    template_name = "gym_form.html"
    success_url = reverse_lazy("gym:member-list")


class MemberUpdateView(UpdateView):
    model = Members
    fields = ["name", "age", "city", "membership"]
    template_name = "gym_form.html"
    success_url = reverse_lazy("gym:member-list")


class MemberDeleteView(DeleteView):
    model = Members
    template_name = "gym_delete.html"
    success_url = reverse_lazy("gym:member-list")


class MembershipListView(ListView):
    model = Membership
    template_name = "membership_list.html"
    context_object_name = "memberships"


class MembershipCreateView(CreateView):
    model = Membership
    fields = ["name", "duration_months", "price"]
    template_name = "membership_form.html"
    success_url = reverse_lazy("gym:membership-list")


class MembershipUpdateView(UpdateView):
    model = Membership
    fields = ["name", "duration_months", "price"]
    template_name = "membership_form.html"
    success_url = reverse_lazy("gym:membership-list")


class MembershipDeleteView(DeleteView):
    model = Membership
    template_name = "membership_delete.html"
    success_url = reverse_lazy("gym:membership-list")

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            messages.error(
                self.request,
                "This membership cannot be deleted while members are assigned to it.",
            )
            return redirect(self.success_url)
