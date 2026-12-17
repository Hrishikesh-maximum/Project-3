from django.test import TestCase
from django.urls import reverse

from .models import Members, Membership


class MemberCrudTests(TestCase):
    def setUp(self):
        self.membership = Membership.objects.create(
            name="Monthly",
            duration_months=1,
            price="500.00",
        )

    def test_member_list_contains_created_member(self):
        Members.objects.create(
            name="Asha",
            age=25,
            city="Pune",
            membership=self.membership,
        )
        response = self.client.get(reverse("gym:member-list"))
        self.assertContains(response, "Asha")

    def test_member_create(self):
        response = self.client.post(
            reverse("gym:member-add"),
            {
                "name": "Rahul",
                "age": 30,
                "city": "Mumbai",
                "membership": self.membership.pk,
            },
        )
        self.assertRedirects(response, reverse("gym:member-list"))
        self.assertTrue(Members.objects.filter(name="Rahul").exists())

    def test_member_update_and_delete(self):
        member = Members.objects.create(
            name="Asha",
            age=25,
            city="Pune",
            membership=self.membership,
        )
        response = self.client.post(
            reverse("gym:member-edit", args=[member.pk]),
            {
                "name": "Asha Shah",
                "age": 26,
                "city": "Mumbai",
                "membership": self.membership.pk,
            },
        )
        self.assertRedirects(response, reverse("gym:member-list"))
        member.refresh_from_db()
        self.assertEqual(member.name, "Asha Shah")

        response = self.client.post(
            reverse("gym:member-delete", args=[member.pk]),
        )
        self.assertRedirects(response, reverse("gym:member-list"))
        self.assertFalse(Members.objects.filter(pk=member.pk).exists())


class MembershipCrudTests(TestCase):
    def test_membership_list_displays_plans(self):
        Membership.objects.create(
            name="Quarterly",
            duration_months=3,
            price="1200.00",
        )

        response = self.client.get(reverse("gym:membership-list"))

        self.assertContains(response, "Quarterly")
        self.assertContains(response, "Add Membership")

    def test_membership_create_update_and_delete(self):
        response = self.client.post(
            reverse("gym:membership-add"),
            {"name": "Annual", "duration_months": 12, "price": "4500.00"},
        )
        self.assertRedirects(response, reverse("gym:membership-list"))
        membership = Membership.objects.get(name="Annual")

        response = self.client.post(
            reverse("gym:membership-edit", args=[membership.pk]),
            {"name": "Yearly", "duration_months": 12, "price": "4800.00"},
        )
        self.assertRedirects(response, reverse("gym:membership-list"))
        membership.refresh_from_db()
        self.assertEqual(membership.name, "Yearly")
        self.assertEqual(str(membership.price), "4800.00")

        response = self.client.post(
            reverse("gym:membership-delete", args=[membership.pk]),
        )
        self.assertRedirects(response, reverse("gym:membership-list"))
        self.assertFalse(Membership.objects.filter(pk=membership.pk).exists())

    def test_membership_assigned_to_member_cannot_be_deleted(self):
        membership = Membership.objects.create(
            name="Monthly",
            duration_months=1,
            price="500.00",
        )
        Members.objects.create(
            name="Asha",
            age=25,
            city="Pune",
            membership=membership,
        )

        response = self.client.post(
            reverse("gym:membership-delete", args=[membership.pk]),
            follow=True,
        )

        self.assertContains(response, "cannot be deleted while members are assigned")
        self.assertTrue(Membership.objects.filter(pk=membership.pk).exists())
