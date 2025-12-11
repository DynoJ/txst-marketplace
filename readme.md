# TXST Marketplace

Flask-based marketplace platform for college students to buy and sell items locally.

## Blog Post
Read about the technical implementation and development process: [TXST Marketplace Development](https://jackbytes.tech/posts/R7nTipEGAj2ztY6vOUCQ)

## Features
- User authentication with Firebase
- Real-time messaging between buyers/sellers
- Email notifications for transactions
- Account verification system
- User rating/review system
- Advanced filtering and search
- Rate limiting for security

## Tech Stack
- **Backend**: Flask, Python
- **Database**: Firebase Firestore
- **Authentication**: Firebase Auth
- **Email**: Gmail SMTP
- **Rate Limiting**: Redis

## Setup
```bash
pip install -r requirements.txt
python runserver.py
```

**Note**: This was a team project for CS3398. My contributions focused on UI/UX design, deployment pipeline, and Firebase integration.
