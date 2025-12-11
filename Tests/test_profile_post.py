import unittest
from unittest.mock import patch, MagicMock
from flask import session
from ganymede_marketplace import app
from firebase_admin import firestore

class ProfilePostAssociationTestCase(unittest.TestCase):
    def setUp(self):
        # Setup Flask app testing environment
        app.config['TESTING'] = True
        self.app = app.test_client()
        # Mock Firebase client
        self.mock_db = patch('ganymede_marketplace.Post.post_route.db').start()
        self.mock_storage = patch('ganymede_marketplace.Post.post_route.bucket').start()
        self.addCleanup(patch.stopall)

    def test_create_post_associates_with_user_profile(self):
        with self.app.session_transaction() as session:
            session['uid'] = 'test_uid'
            session['username'] = 'test_user'

        # Mock form data submission for creating a post
        form_data = {
            'title': 'Test Post',
            'description': 'Test Description',
            'price': 10.99,
            'category': 'Electronics',
            'subcategory': 'Phones',
            'image_urls': 'image.jpg'
        }
        
        # Mock Firestore operations
        mock_user_ref = MagicMock()
        self.mock_db.collection.return_value.document.return_value = mock_user_ref
        mock_post_ref = MagicMock()
        mock_post_ref.id = 'test_post_id'
        self.mock_db.collection.return_value.add.return_value = (None, mock_post_ref)

        response = self.app.post('/create-post', data=form_data, follow_redirects=True)

        # Check post created and added to user's post_ids
        self.assertEqual(response.status_code, 200)
        self.mock_db.collection.assert_called_with('posts')
        self.mock_db.collection.return_value.document.assert_called_with('test_uid')
        mock_user_ref.update.assert_called_with({
            'post_ids': firestore.ArrayUnion(['test_post_id'])
        })


    def test_user_profile_displays_associated_posts(self):
        with self.app.session_transaction() as session:
            session['uid'] = 'test_uid'  

        # Mocking Firestore behavior
        mock_user_ref = MagicMock()
        mock_user_ref.get.return_value.exists = True
        mock_user_ref.get.return_value.to_dict.return_value = {
            'username': 'test_user',
            'email': 'test_user@txstate.edu',
            'major': 'Computer Science',
            'academic_year': 'Senior',
            'interests': 'Programming, AI',
            'post_ids': ['test_post_id'],  # Ensure this key matches what your profile code uses
            'star_distribution': [0, 0, 0, 0, 0],
            'average_rating': 0,
            'bar_widths': [0, 0, 0, 0, 0]
        }

        with patch('ganymede_marketplace.Profile.profile_route.db.collection') as mock_collection:
            mock_collection.return_value.document.return_value = mock_user_ref

            # Mock the get_post function
            def mock_get_post(post_id):
                if post_id == 'test_post_id':
                    return {
                        'id': post_id,
                        'title': 'Test Post',
                        'description': 'Test Description',
                        'price': 10.99,
                        'image_urls': []
                    }
                return None

            with patch('ganymede_marketplace.Profile.profile_route.get_post', side_effect=mock_get_post):
                response = self.app.get('/profile')  

        # Check if the response contains the expected post title
        self.assertIn(b'Test Post', response.data)  

if __name__ == '__main__':
    unittest.main()
