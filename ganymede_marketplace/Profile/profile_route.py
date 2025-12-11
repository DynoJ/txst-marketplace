from flask import Blueprint, request, render_template, redirect, url_for, session, flash
from firebase_admin import firestore, storage
import random
from ..Users.users_route import verification_required 
import datetime

# Create a blueprint for profile-related routes
profile_bp = Blueprint('profile', __name__)

db = firestore.client()

# Route for displaying a user's profile
@profile_bp.route('/profile', methods=['GET', 'POST'])
@verification_required
def profile():
    try:
        uid = session.get('uid')
        if not uid:
            flash("No user logged in", 'danger')
            return redirect(url_for('users.register'))

        user_ref = db.collection('users').document(uid)
        user_profile = user_ref.get()

        if user_profile.exists:
            user_data = user_profile.to_dict()  # Convert the Firestore document to a dictionary
            
            # Get profile picture
            profile_picture_url = user_data.get('profile_url')
            if not profile_picture_url:  # If no profile picture found, use default
                bucket = storage.bucket()
                default_blob = bucket.blob('profile/defaultprofile.jpeg')
                default_blob.make_public()
                profile_picture_url = default_blob.public_url
            
            # Retrieve star distribution and total reviews for displaying the graph
            star_distribution = user_data.pop('star_distribution', [0, 0, 0, 0, 0])  # Remove 'star_distribution' from user_data
            total_reviews = sum(star_distribution)

            if total_reviews > 0:
                bar_widths = [(count / total_reviews) * 100 for count in star_distribution]
                average_rating = sum((i+1) * count for i, count in enumerate(star_distribution)) / total_reviews
            else:
                bar_widths = [0, 0, 0, 0, 0]
                average_rating = 0

            user_ref.update({
                'bar_widths': bar_widths,
                'average_rating': average_rating
            })
            
            return render_template('Profile/profile.html', 
                                profile_picture_url=profile_picture_url,  # Changed this line
                                star_distribution=star_distribution, 
                                total_reviews=total_reviews,
                                get_post=get_post,
                                **user_data)
        else:
            raise ValueError("User profile not found in Firestore.")
    
    except Exception as e:
            print(f"An error occurred: {e}")
            return render_template('Error/error.html')

# Route for editing a user's profile
DEFAULT_PROFILE_PATH = 'profile/defaultprofile.jpeg'

def copy_default_profile(user_id):
    """Creates a copy of the default profile picture for a specific user"""
    try:
        bucket = storage.bucket()
        # Get the default profile blob
        default_blob = bucket.blob(DEFAULT_PROFILE_PATH)
        
        # Generate new unique path for the copy
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        new_path = f'profile/{user_id}/default_profile_{timestamp}.png'
        new_blob = bucket.blob(new_path)
        
        # Copy the default profile picture
        bucket.copy_blob(default_blob, bucket, new_blob.name)
        new_blob.make_public()
        
        return {
            'profile_url': new_blob.public_url,
            'profile_blob_path': new_path
        }
    except Exception as e:
        print(f"Error copying default profile: {e}")
        # If copy fails, return the original default path
        default_blob.make_public()
        return {
            'profile_url': default_blob.public_url,
            'profile_blob_path': DEFAULT_PROFILE_PATH
        }

@profile_bp.route('/profile/edit', methods=['GET', 'POST'])
@verification_required
def edit_profile():
    uid = session.get('uid')
    if not uid:
        flash("No user logged in", 'danger')
        return redirect(url_for('users.register'))

    user_ref = db.collection('users').document(uid)

    if request.method == 'POST':
        # Get current user data first
        current_data = user_ref.get().to_dict()

        update_data = {
            'username': request.form.get('username', ''),
            'major': request.form.get('major', ''),
            'academic_year': request.form.get('academic_year', ''),
            'interests': request.form.get('interests', ''),
            'facebook_link': request.form.get('facebook', ''),
            'linkedin_link': request.form.get('linkedin', ''),
            'twitter_link': request.form.get('twitter', ''),
            'review_count': int(request.form.get('review_count', 0)) if request.form.get('review_count') else 0
        }

        # Handle profile picture
        if 'files[]' in request.files and request.files['files[]'].filename:
            image = request.files['files[]']
            if not image.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                flash("Invalid file type", 'danger')
                return redirect(request.url)
            
            if image.content_length > 10 * 1024 * 1024:  # 10MB limit
                flash("File is too large", 'danger')
                return redirect(request.url)
            
            # Delete old profile picture
            if 'profile_blob_path' in current_data:
                try:
                    old_blob = storage.bucket().blob(current_data['profile_blob_path'])
                    old_blob.delete()
                except Exception as e:
                    print(f"Error deleting old profile picture: {e}")
            
            # Upload new picture
            bucket = storage.bucket()
            blob = bucket.blob(f'profile/{uid}/{image.filename}')
            blob.upload_from_file(image)
            blob.make_public()
            
            update_data['profile_url'] = blob.public_url
            update_data['profile_blob_path'] = blob.name
        else:
            # No file uploaded, create a copy of default profile
            profile_data = copy_default_profile(uid)
            update_data['profile_url'] = profile_data['profile_url']
            update_data['profile_blob_path'] = profile_data['profile_blob_path']

        # Update the user's information in Firestore
        user_ref.update(update_data)
        flash("Profile updated successfully", 'success')
        return redirect(url_for('profile.profile'))

    # GET request - display the form
    user_profile = user_ref.get()
    if user_profile.exists:
        return render_template('Edit/edit_profile.html', **user_profile.to_dict())
    else:
        flash("User profile not found", 'danger')
        return redirect(url_for('users.register'))
    
@profile_bp.route('/profile/<user_id>', methods=['GET'])
@verification_required
def view_profile(user_id): 
    try:
        user_ref = db.collection('users').document(user_id)
        user_profile = user_ref.get()

        if not user_profile.exists:
            flash("User profile not found", "danger")
            return redirect(url_for('users.register'))

        user_data = user_profile.to_dict()

        profile_picture = user_data.pop('profile_url', None)
        star_distribution = user_data.pop('star_distribution', [0, 0, 0, 0, 0])
        review_count = user_data.pop('review_count', 0)
        bar_widths = user_data.pop('bar_widths', [0, 0, 0, 0, 0])
        user_data.pop('average_rating', None) 

        if not profile_picture:
            bucket = storage.bucket()
            default_blob = bucket.blob('profile/defaultprofile.jpeg')
            default_blob.make_public()
            profile_picture = default_blob.public_url

        reviews = db.collection('reviews')\
            .where('reviewed_user_id', '==', user_id)\
            .order_by('created_at', direction=firestore.Query.DESCENDING)\
            .stream()

        reviews_list = []
        for review in reviews:
            review_data = review.to_dict()
            review_data['id'] = review.id
            review_data['created_at'] = review_data['created_at'].strftime("%Y-%m-%d %H:%M:%S")
            reviews_list.append(review_data)

        total_reviews = sum(star_distribution)
        if total_reviews > 0:
            bar_widths = [(count / total_reviews) * 100 for count in star_distribution]
            average_rating = sum((i + 1) * count for i, count in enumerate(star_distribution)) / total_reviews
        else:
            bar_widths = [0, 0, 0, 0, 0]
            average_rating = 0

        return render_template(
            'Profile/view_profile.html',
            profile_picture=profile_picture,
            star_distribution=star_distribution,
            review_count=total_reviews,
            user_id=user_id,
            bar_widths=bar_widths,
            average_rating=average_rating,
            reviews=reviews_list,
            get_post=get_post,
            **user_data
        )

    except Exception as e:
        print(f"Error fetching profile: {e}")
        return render_template('Error/error.html')

@profile_bp.route('/profile/<user_id>/submit-review', methods=['POST'])
@verification_required
def submit_review(user_id):
    try:
        reviewer_id = session.get('uid')
        if not reviewer_id:
            flash("You must be logged in to submit a review.", "danger")
            return redirect(url_for('users.login'))

        if reviewer_id == user_id:
            flash("You cannot review yourself.", "danger")
            return redirect(url_for('profile.view_profile', user_id=user_id))

        rating = int(request.form.get('rating'))
        if rating < 1 or rating > 5:
            flash("Rating must be between 1 and 5.", "danger")
            return redirect(url_for('profile.view_profile', user_id=user_id))

        existing_review = db.collection('reviews')\
            .where('reviewer_id', '==', reviewer_id)\
            .where('reviewed_user_id', '==', user_id)\
            .get()

        if len(list(existing_review)) > 0:
            flash("You have already reviewed this user.", "danger")
            return redirect(url_for('profile.view_profile', user_id=user_id))

        reviewer_ref = db.collection('users').document(reviewer_id)
        reviewer_doc = reviewer_ref.get()
        if not reviewer_doc.exists:
            flash("Reviewer not found.", "danger")
            return redirect(url_for('profile.view_profile', user_id=user_id))
        
        reviewer_data = reviewer_doc.to_dict()
        reviewer_username = reviewer_data.get('username', 'Anonymous')

        review_data = {
            'reviewed_user_id': user_id,
            'reviewer_id': reviewer_id,
            'reviewer_username': reviewer_username,
            'rating': rating,
            'created_at': datetime.datetime.now(datetime.timezone.utc),
        }
        db.collection('reviews').add(review_data)

        user_ref = db.collection('users').document(user_id)
        user_doc = user_ref.get()
        if user_doc.exists:
            user_data = user_doc.to_dict()
            star_distribution = user_data.get('star_distribution', [0, 0, 0, 0, 0])
            star_distribution[rating - 1] += 1
            
            total_reviews = sum(star_distribution)
            average_rating = sum((i + 1) * count for i, count in enumerate(star_distribution)) / total_reviews
            
            user_ref.update({
                'star_distribution': star_distribution,
                'average_rating': round(average_rating, 2),
                'review_count': total_reviews
            })

        flash("Review submitted successfully.", "success")
        return redirect(url_for('profile.view_profile', user_id=user_id))

    except Exception as e:
        print(f"Error submitting review: {e}")
        flash("An error occurred while submitting your review.", "danger")
        return redirect(url_for('profile.view_profile', user_id=user_id))


# Helper function to get post details
def get_post(post_id):
    """Retrieve post details from Firestore."""
    post_ref = db.collection('posts').document(post_id)
    post = post_ref.get()
    if post.exists:
        return post.to_dict()
    return None
