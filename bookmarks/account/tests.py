from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase

from . import views


class EditViewTests(TestCase):
	def test_edit_page_creates_missing_profile(self):
		user = get_user_model().objects.create_user(
			username='testuser',
			password='secret12345'
		)
		request = RequestFactory().get('/account/edit/')
		request.user = user

		response = views.edit(request)

		self.assertEqual(response.status_code, 200)
		self.assertTrue(hasattr(user, 'profile'))
