import unittest
from unittest.mock import patch, MagicMock
from ganymede_marketplace import app


class SupportMessageTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    @patch('ganymede_marketplace.Support.support_route.mail.send')  #TEST VALID SUPPORT MESSAGE
    def test_valid_support_message(self, mock_mail_send):
        response = self.app.post('/support', data={
            'email': 'testing123@txstate.edu',
            'message': 'Support message.'
        })

        # Assertions
        mock_mail_send.assert_called_once()
        sent_message = mock_mail_send.call_args[0][0]

        self.assertEqual(sent_message.recipients, ['Ganymedemarketplace@gmail.com'])
        self.assertIn('Support message.', sent_message.body)
        self.assertEqual(response.status_code, 200)


    @patch('ganymede_marketplace.Support.support_route.mail.send')  #TEST INVALID EMAIL
    def test_invalid_email(self, mock_mail_send):
        response = self.app.post('/support', data={
            'email': 'invalid_email',
            'message': 'This is a test message.'
        })
        
        # Assertions
        mock_mail_send.assert_not_called()
        self.assertIn(b'Enter a valid email address.', response.data)
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
