from unittest import TestCase
from Grocery_App_Function import *

class Grocery_Function(TestCase):
	def test_that_Glocery_add_Grocery_cannot_accept_number(self):
		actual = 123
		expected = ('wrong input')
		self.assertEqual(expected, actual)
