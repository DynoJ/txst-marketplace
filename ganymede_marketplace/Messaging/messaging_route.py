from flask import Blueprint, jsonify, request, session, render_template
from firebase_admin import firestore
from cryptography.fernet import Fernet
from datetime import datetime, timedelta
import logging

messaging_bp = Blueprint('messaging', __name__)

db = firestore.client()

# Encryption key for messages
encryption_key = Fernet.generate_key()
print(encryption_key.decode())

# Limit the amount of messages users can send per minute
# To avoid spam
MAX_MESSAGES_PER_MINUTE = 10

@messaging_bp.route('/messages')
def messages():
    return render_template('Messages/messages.html')


@messaging_bp.route('/start_conversation', methods=['POST'])
def start_conversation():
    data = request.json
    post_id = data.get('post_id')
    post_title = data.get('post_title')  # Include title from the frontend
    buyer_id = data.get('buyer_id')  # From session
    seller_id = data.get('seller_id')  # From post data

    # Guaranteed unique conversation ID
    conversation_id = f"{buyer_id}_{seller_id}_{post_id}"

    # Check if conversation already exists
    conversation_ref = db.collection('messages').document(conversation_id)
    conversation = conversation_ref.get()
    if not conversation.exists:
        # Create a new conversation
        conversation_ref.set({
            'post_id': post_id,
            'post_title': post_title,  # Add title to the conversation
            'participants': [buyer_id, seller_id],
            'messages': [],
            'encryption_key': encryption_key.decode()
        })

    return jsonify({'conversation_id': conversation_id})

@messaging_bp.route('/send_message', methods=['POST'])
def send_message():
    try:
        # Parse request data
        data = request.get_json()
        conversation_id = data.get('conversation_id')
        sender_id = data.get('sender_id')
        content = data.get('content')

        # Reference the Firestore document for the conversation
        conversation_ref = db.collection('messages').document(conversation_id)
        conversation = conversation_ref.get()

        # Rate limiting by checking how many messages were sent since a minute ago
        current_time = datetime.utcnow()
        one_minute_ago = current_time - timedelta(minutes=1)

        messages_ref = conversation_ref.collection('messages')
        recent_messages = messages_ref.where('timestamp', '>=', one_minute_ago).stream()
        recent_message_count = sum(1 for _ in recent_messages)

        if recent_message_count >= MAX_MESSAGES_PER_MINUTE:
            return jsonify({'error': 'Rate limit exceeded. Please wait before sending more messages.'}), 429

        # Encrypt messages before storing
        encryption_key = conversation.to_dict().get('encryption_key')
        fernet = Fernet(encryption_key.encode())

        encrypted_content = fernet.encrypt(content.encode())

        # Add a message to the "messages" subcollection
        message_data = {
            'sender': sender_id,
            'content': encrypted_content.decode(),
            'timestamp': firestore.SERVER_TIMESTAMP,  # Use server timestamp
            'is_read': False
        }

        # Add the new message as a document in the 'messages' subcollection
        conversation_ref.collection('messages').add(message_data)

        return jsonify({'success': True}), 200

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        return jsonify({'error': str(e)}), 400

@messaging_bp.route('/get_messages/<conversation_id>', methods=['GET'])
def get_messages(conversation_id):
    try:
        messages_ref = db.collection('messages').document(conversation_id).collection('messages')
        messages = messages_ref.order_by('timestamp').stream()  # Order by timestamp

        conversation_ref = db.collection('messages').document(conversation_id)
        conversation = conversation_ref.get()

        # Retrieve encryption key for decrypting
        encryption_key = conversation.to_dict().get('encryption_key')
        fernet = Fernet(encryption_key.encode())

        message_list = []
        for message in messages:
            message_data = message.to_dict()
            # Decrypt messages for viewing
            encrypted_content = message_data['content'].encode()
            decrypted_content = fernet.decrypt(encrypted_content).decode()
            # Convert Firestore timestamp to a standard Python datetime
            timestamp = message_data.get('timestamp')
            if timestamp:
                # Convert Firestore Timestamp to Python datetime
                message_data['timestamp'] = timestamp.timestamp()  # Convert to Unix timestamp (seconds)
            message_list.append({
                'sender': message_data.get('sender'),
                'content': decrypted_content,
                'timestamp': message_data.get('timestamp')  # Include the timestamp
            })

        return jsonify({'messages': message_list}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400



@messaging_bp.route('/get_conversations', methods=['GET'])
def get_conversations():
    user_id = session['uid']  # Replace with actual session logic
    conversations_ref = db.collection('messages').where('participants', 'array_contains', user_id)
    conversations = conversations_ref.stream()

    conversation_list = []
    for conversation in conversations:
        conversation_data = conversation.to_dict()
        conversation_list.append({
            'id': conversation.id,
            'post_title': conversation_data.get('post_title', 'Untitled Conversation')  # Fallback if title is missing
        })

    return jsonify({'conversations': conversation_list})

@messaging_bp.route('/get_conversation_details/<conversation_id>', methods=['GET'])
def get_conversation_details(conversation_id):
    try:
        # Get the conversation data from Firestore
        conversation_ref = db.collection('messages').document(conversation_id)
        conversation = conversation_ref.get()
        if not conversation.exists:
            return jsonify({'success': False, 'message': 'Conversation not found'}), 404

        conversation_data = conversation.to_dict()
        participants = conversation_data.get('participants', [])
        
        # Get the current user ID (assuming it's stored in session)
        current_user_id = session['uid']
        
        # Determine the other participant
        other_participant_id = next((pid for pid in participants if pid != current_user_id), None)
        
        if other_participant_id:
            # Fetch the user details (e.g., name) of the other participant
            user_ref = db.collection('users').document(other_participant_id)
            user = user_ref.get()
            
            if user.exists:
                user_data = user.to_dict()
                participant_name = user_data.get('username', 'Unknown User')
                return jsonify({'success': True, 'participantName': participant_name})

        return jsonify({'success': False, 'message': 'Participant not found'}), 404

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    
@messaging_bp.route('/get_unread_count', methods=['GET'])
def get_unread_count():
    user_id = session['uid']
    conversations_ref = db.collection('messages').where('participants', 'array_contains', user_id)
    conversations = conversations_ref.stream()

    unread_count = {}
    for conversation in conversations:
        conversation_id = conversation.id
        messages_ref = db.collection('messages').document(conversation_id).collection('messages')
        unread_messages = messages_ref.where('is_read', '==', False).where('sender', '!=', user_id).stream()
        unread_count[conversation_id] = sum(1 for _ in unread_messages)

    return jsonify({'unread_counts': unread_count})

@messaging_bp.route('/mark_as_read/<conversation_id>', methods=['POST'])
def mark_as_read(conversation_id):
    if 'uid' not in session:
        return jsonify({'error': 'User not logged in'}), 403

    user_id = session['uid']
    try:
        # Fetch unread messages for the conversation
        messages_ref = db.collection('messages').document(conversation_id).collection('messages')
        unread_messages = messages_ref.where('is_read', '==', False).where('sender', '!=', user_id).stream()

        # Mark all unread messages as read
        for message in unread_messages:
            message.reference.update({'is_read': True})

        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
