import unittest
from unittest.mock import patch, MagicMock
from ganymede_marketplace import app


# Tests account creation
# MOCK TEST - Doesn't affect database
# Use 'python -m unittest discover -s tests' to test
class AccountCreationTestCase(unittest.TestCase):
    
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def setup_mocks(self, mock_db, mock_auth):
        self.mock_user = MagicMock()
        self.mock_user.uid = 'test_user_id'
        mock_auth.create_user.return_value = self.mock_user

        self.mock_collection = MagicMock()
        mock_db.collection.return_value = self.mock_collection
        self.mock_document = MagicMock()
        self.mock_collection.document.return_value = self.mock_document
    
    @patch('ganymede_marketplace.Users.users_route.auth')
    @patch('ganymede_marketplace.Users.users_route.db')
    def test_account_creation_success(self, mock_db, mock_auth):   # ACCOUNT CREATION TEST
        self.setup_mocks(mock_db, mock_auth)
        response = self.app.post('/accountCreation', data={
            'username': 'testuser',
            'email': 'new_test@txstate.edu',
            'password': 'password123',
            'confirm_password': 'password123'
        })

        # Assertions
        self.assertEqual(response.status_code, 200)
        mock_db.collection.assert_called_once_with('users')
        self.mock_document.set.assert_called_once()

    @patch('ganymede_marketplace.Users.users_route.auth')
    @patch('ganymede_marketplace.Users.users_route.db')
    def test_account_creation_bad_email(self, mock_db, mock_auth):   # BAD EMAIL TEST
        response = self.app.post('/accountCreation', data={
            'username': 'testuser',
            'email': 'invalidemail@notvalid.com',
            'password': 'password123',
            'confirm_password': 'password123'
        })

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Email must be a @txstate.edu address.", response.data)
        mock_db.collection.assert_not_called()

    @patch('ganymede_marketplace.Users.users_route.auth')
    @patch('ganymede_marketplace.Users.users_route.db')
    def test_account_creation_short_password(self, mock_db, mock_auth):   # SHORT PASSWORD TEST
        response = self.app.post('/accountCreation', data={
            'username': 'testuser',
            'email': 'notinvalidemail@txstate.edu',
            'password': 'p',
            'confirm_password': 'p'
        })

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Password should be at least 6 characters long.", response.data)
        mock_db.collection.assert_not_called()

    @patch('ganymede_marketplace.Users.users_route.auth')
    @patch('ganymede_marketplace.Users.users_route.db')
    def test_account_creation_mismatched_passwords(self, mock_db, mock_auth):   # MISMATCHED PASSWORDS TEST
        response = self.app.post('/accountCreation', data={
            'username': 'testuser',
            'email': 'notinvalidemail@txstate.edu',
            'password': 'p',
            'confirm_password': 'pp'
        })

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Passwords must match.", response.data)
        mock_db.collection.assert_not_called()

    @patch('ganymede_marketplace.Users.users_route.auth')
    @patch('ganymede_marketplace.Users.users_route.db')
    def test_account_creation_bad_username(self, mock_db, mock_auth):   # BAD USERNAME TEST
        response = self.app.post('/accountCreation', data={
            'username': 'tt',  # Too short
            'email': 'a@txstate.edu',
            'password': 'pppppp',
            'confirm_password': 'pppppp'
        })

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Username must be at least 3 characters long.", response.data)
        mock_db.collection.assert_not_called()


if __name__ == "__main__":
    unittest.main()
