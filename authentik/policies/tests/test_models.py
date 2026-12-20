"""policy model tests"""

from django.test import TestCase

from authentik.core.models import Application, Group
from authentik.events.utils import sanitize_item
from authentik.lib.generators import generate_id
from authentik.policies.models import PolicyBinding, PolicyBindingModel


class TestPolicyBindingModel(TestCase):
    """PolicyBinding model tests"""

    def test_str_target_deleted(self):
        """A binding whose target row is gone can still be turned into a string"""
        app = Application.objects.create(name=generate_id(), slug=generate_id())
        group = Group.objects.create(name=generate_id())
        binding = PolicyBinding.objects.create(target=app, group=group, order=0)
        # Load the binding without its target, as a cascade delete leaves it in memory
        binding = PolicyBinding.objects.get(pk=binding.pk)
        PolicyBindingModel.objects.filter(pk=app.pk).delete()

        self.assertEqual(str(binding), f"Binding - #0 to Group {group.name}")
        # Log events serialize the binding the same way
        self.assertEqual(sanitize_item(binding)["name"], f"Binding - #0 to Group {group.name}")
