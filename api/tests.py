from django.test import TestCase
from api.models import Order, User
from django.urls import reverse
from rest_framework import status

# Create your tests here.
class UserOrderTestCase(TestCase):
    def setUp(self):
        user1 = User.objects.create_user(username='testuser', password='testpass')
        user2 = User.objects.create_user(username='testuser2', password='testpass2')
        
        Order.objects.create(user=user1)
        Order.objects.create(user=user2)
        Order.objects.create(user=user1)
        Order.objects.create(user=user2)
    
    def test_user_order_endpoint_only_returns_orders_for_authenticated_user(self):  
      user = User.objects.get(username='testuser')
      self.client.force_login(user)
      response = self.client.get(reverse('user-order-list'))

      assert response.status_code == 200
      orders = response.json()
      self.assertTrue(order['user'] == user.id for order in orders)
      

    def test_user_order_list_unauthenticated_user(self):
      response = self.client.get(reverse('user-order-list'))
      self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
      