from flask import Blueprint, render_template, redirect, url_for, request, jsonify, session
from firebase_admin import firestore, storage
from ganymede_marketplace.Post.post_form import PostForm, EditForm
from datetime import datetime
from ..Users.users_route import verification_required 

# Create a blueprint for posts-related routes
posts_bp = Blueprint('posts', __name__)

# Firestore database reference
db = firestore.client()
bucket = storage.bucket()

# Define maximum posts per user
MAX_POSTS_PER_USER = 10

@posts_bp.route('/create-post', methods=['GET', 'POST'])
@verification_required
def create_post():
    form = PostForm()
    error_message = None
    
    # Check post limit immediately on page load
    uid = session.get('uid')
    user_ref = db.collection('users').document(uid)
    user_doc = user_ref.get()
    
    if user_doc.exists:
        user_data = user_doc.to_dict()
        post_ids = user_data.get('post_ids', [])
        
        if len(post_ids) >= MAX_POSTS_PER_USER:
            error_message = f'Maximum limit of {MAX_POSTS_PER_USER} posts reached!'
            return render_template('CreatePost/create_post.html', form=form, error_message=error_message)

    if form.validate_on_submit():
        # We don't need to check again since we already checked above
        title = form.title.data
        keywords = title.lower().split()
        description = form.description.data
        price = form.price.data
        category = request.form['category']
        subcategory = request.form['subcategory']

        # Initialize empty list for image URLs
        image_urls = []

        # Handle multiple files
        files = request.files.getlist('images')
        
        if files:
            for file in files:
                if file and file.filename != '':
                    try:
                        import time
                        unique_filename = f"{int(time.time())}_{file.filename}"
                        blob = bucket.blob(f"images/{unique_filename}")
                        blob.upload_from_file(file.stream, content_type=file.content_type)
                        blob.make_public()
                        image_urls.append(blob.public_url)
                    except Exception as e:
                        print(f"Error uploading image: {e}")
                        return jsonify({'error': 'File upload failed'}), 500

        post_data = {
            'title': title,
            'keywords': keywords,
            'description': description,
            'price': price, 
            'category': category,
            'subcategory': subcategory,
            'image_urls': image_urls,
            'created_at': firestore.SERVER_TIMESTAMP,
            'user_id': uid,
            'username': session.get('username')
        }

        # Add the post and get its ID
        post_ref = db.collection('posts').add(post_data)
        post_id = post_ref[1].id

        # Update the user's post_ids array
        user_ref.update({
            'post_ids': firestore.ArrayUnion([post_id])
        })

        return redirect(url_for('posts.marketplace', success=True))

    return render_template('CreatePost/create_post.html', form=form, error_message=error_message)

@posts_bp.route('/post/<post_id>', methods=['GET'])
@verification_required
def view_post(post_id):
    post_ref = db.collection('posts').document(post_id)
    post = post_ref.get()

    if post.exists:
        post_data = post.to_dict()
        post_data['id'] = post.id
        user_id = post_data.get('user_id')

        # Check if post is in user's wishlist
        current_user_id = session.get('uid')
        if current_user_id:
            user_ref = db.collection('users').document(current_user_id)
            user_doc = user_ref.get()
            if user_doc.exists:
                user_data = user_doc.to_dict()
                post_data['is_wishlisted'] = post_id in user_data.get('wishlist', [])

        # Get seller information
        seller_ref = db.collection('users').document(user_id)
        seller_profile = seller_ref.get()
        
        if seller_profile.exists:
            user_data = seller_profile.to_dict()
            profile_picture = user_data.get('profile_url')

            if not profile_picture:
                default_blob = bucket.blob('profile/defaultprofile.png')
                default_blob.make_public()
                profile_picture = default_blob.public_url

            # Compare user_id with the uid in the session
            if user_id == session.get('uid'):
                return render_template('Posts/own_post.html', post=post_data, user_data=user_data, profile_picture=profile_picture)

            else: 
                return render_template('Posts/post.html', post=post_data, user_data=user_data, profile_picture=profile_picture)
    
    return "ERROR: Post not found", 404

@posts_bp.route('/posts/<post_id>/delete', methods=['POST'])
def delete_post(post_id):
    post_ref = db.collection('posts').document(post_id)
    post = post_ref.get()
    
    if post.exists:
        post_data = post.to_dict()
        user_id = post_data.get('user_id')  # Get the user ID from the post

        # Delete associated images from storage
        if 'image_urls' in post_data:
            for image_url in post_data['image_urls']:
                try:
                    # Extract the image path from the URL
                    image_path = image_url.split('/o/')[1].split('?')[0]
                    blob = bucket.blob(image_path)
                    blob.delete()
                except Exception as e:
                    print(f"Error deleting image: {e}")
        
        # Update user's post_ids array
        if user_id:
            user_ref = db.collection('users').document(user_id)
            user_ref.update({
                'post_ids': firestore.ArrayRemove([post_id])  # Remove the post_id from the array
            })
        
        # Delete the post
        post_ref.delete()
    
    return redirect(url_for('posts.marketplace'))

@posts_bp.route('/post/<post_id>/toggle_wishlist', methods=['POST'])
def toggle_wishlist(post_id):
    # Check if user is logged in
    user_id = session.get('uid')
    if not user_id:
        return jsonify({'error': 'User not logged in'}), 401

    try:
        # Check if post exists
        post_ref = db.collection('posts').document(post_id)
        post_doc = post_ref.get()
        
        if not post_doc.exists:
            return jsonify({'error': 'Post not found'}), 404

        # Get user document
        user_ref = db.collection('users').document(user_id)
        user_doc = user_ref.get()

        if not user_doc.exists:
            return jsonify({'error': 'User not found'}), 404

        # Get current wishlist
        user_data = user_doc.to_dict()
        wishlist = user_data.get('wishlist', [])

        # Toggle wishlist
        if post_id in wishlist:
            user_ref.update({
                'wishlist': firestore.ArrayRemove([post_id])
            })
            return jsonify({'message': 'Removed from wishlist'})
        else:
            user_ref.update({
                'wishlist': firestore.ArrayUnion([post_id])
            })
            return jsonify({'message': 'Added to wishlist'})

    except Exception as e:
        print(f"Error in toggle_wishlist: {e}")
        return jsonify({'error': str(e)}), 500
    
@posts_bp.route('/marketplace', methods=['GET'])
@verification_required
def marketplace():
    search_query = request.args.get('search', '').lower()
    category_filter = request.args.get('category_filter', '')
    subcategory_filter = request.args.get('subcategory_filter', '')
    sort_option = request.args.get('sort', '')

    user_id = session.get('uid')
    user_wishlist = []
    if user_id:
        user_ref = db.collection('users').document(user_id)
        user_doc = user_ref.get()
        if user_doc.exists:
            user_data = user_doc.to_dict()
            user_wishlist = user_data.get('wishlist', [])

    posts_ref = db.collection('posts')
    
    if search_query:
        posts_ref = posts_ref.where('keywords', 'array_contains', search_query)
    
    if category_filter:
        posts_ref = posts_ref.where('category', '==', category_filter)
        
    if subcategory_filter:
        posts_ref = posts_ref.where('subcategory', '==', subcategory_filter)

    if sort_option == 'price_asc':
        posts_ref = posts_ref.order_by('price')
    elif sort_option == 'price_desc':
        posts_ref = posts_ref.order_by('price', direction=firestore.Query.DESCENDING)
    elif sort_option == 'date_desc':
        posts_ref = posts_ref.order_by('created_at', direction=firestore.Query.DESCENDING)
    elif sort_option == 'date_asc':
        posts_ref = posts_ref.order_by('created_at')

    posts = posts_ref.stream()
    
    post_list = []
    for post in posts:
        post_dict = post.to_dict()
        post_dict['id'] = post.id
        
        post_dict['is_wishlisted'] = post.id in user_wishlist
        
        created_at = post_dict.get('created_at')
        if created_at:
            post_dict['created_at'] = created_at.strftime("%m/%d/%Y %H:%M:%S")
            
        if sort_option != 'wishlist_only' or post.id in user_wishlist:
            post_list.append(post_dict)

    return render_template('Market/marketplace.html', posts=post_list)

@posts_bp.route('/edit/<post_id>', methods=['GET', 'POST'])
@verification_required
def edit_post(post_id):
    form = EditForm()
    post_ref = db.collection('posts').document(post_id)
    post = post_ref.get()

    if post.exists:
        post_data = post.to_dict()

        # Populate the form with existing data on GET request
        if request.method == 'GET':
            form.title.data = post_data['title']
            form.description.data = post_data['description']

            form.price.data = post_data['price']
        if form.validate_on_submit():
            # Collect updated form data
            title = form.title.data
            keywords = title.lower().split()
            description = form.description.data
            price = form.price.data

            # Update post data
            post_data.update({
                'title': title,
                'keywords': keywords,
                'description': description,
                'price': price,
            })

            # Update the post in Firestore
            try:
                post_ref.update(post_data)
                print("Firestore update successful")
            except Exception as e:
                print(f"Error updating Firestore: {e}")
            
            # Redirect to the updated post
            return redirect(url_for('posts.view_post', post_id=post_id))
        else:
            print(form.errors)  # Show validation errors if any
            print("Form did not validate")

        # Render the edit post template
        return render_template('Edit/edit_post.html', form=form, post=post_data)

    return "ERROR: Post not found", 404
