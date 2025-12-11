# Ganymede marketplace

![alt text](ganymede.png)

> The Texas State Student Marketplace is an online platform designed exclusively for students of Texas State University. This marketplace allows students to buy, sell, and trade goods within their community, offering a secure and convenient way to connect with fellow students. From textbooks to dorm essentials, our webapp caters specifically to the needs of the Texas State student body, ensuring a safe and easy way to exchange items on campus.

## Table of Contents

- [Ganymede marketplace](#ganymede-marketplace)
  - [Table of Contents](#table-of-contents)
  - [General Information](#general-information)
  - [Technologies Used](#technologies-used)
  - [Project Status](#project-status)
  - [Features](#features)
  - [TODO](#todo)
  - [Contact](#contact)

<!-- * [License](#license) -->

## General Information

- The Ganymede marketplace addresses the challenges students face when trying to find affordable, second-hand items like textbooks, electronics, and furniture on campus.
- It makes the buying and selling useful supplies and other goods simple and nearby, which helps promote the safety of both parties as well as fostering a sense of community.
- We undertook this project to create something that would positively benefit our community, and to create something that we ourselves would use.

<!-- You don't have to answer all the questions - just the ones relevant to your project. -->

## Technologies Used

- Flask(https://flask.palletsprojects.com/en/3.0.x/)
- Python(https://www.python.org/doc/)
- Canvas API(https://canvas.instructure.com/doc/api/)
- Firebase Realtime Database(https://firebase.google.com/docs/database/web/start)

## Project Status

Project is: In progress

## Features

Sprint 1

- Chase Calodney: "Added account creation functionality and support messaging system"

  - Jira Task: CP-14 Create user registration form - Added forms and html for account creation page
    - [CP-14](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-14), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/5)
  
  - Jira Task: CP-16 Store user details inside database - Added database support for Firestore to keep track of users
    - [CP-16](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-16), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/8)
  
  - Jira Task: CP-18 - Integrate flash messages for registration feedback - Registration text fields check for password length, username length, and @txstate emails
    - [CP-18](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-18), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/6)
  
  - Jira Task: CP-53 - Implement logout option for users - Users have a logout button on their profile now
    - [CP-53](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/6), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/13)
  
  - Jira Task: CP-17 - Create unit tests for registration - Mock test valid and invalid account creation attempts
    - [CP-17](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-17), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/15)
 
  - Jira Task: CP-43 - Create unit tests for user complaints
    - [CP-43](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-43), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/18/)
  
  - Jira Task: CP-41 - Create backend logic to handle messages - Use company email to send user message to itself
    - [CP-41](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-41), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/17)
  
  - Jira Task: CP-40 - Design support messaging interface - Support page setup
    - [CP-40](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-40), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/16)
    
- Jack Kammerer: "Attempted to add a Messaging System Functionality and Firebase Authentication"

  - Jira Task: CP-46 Research on Firebase, but specified on Messenger api
    - [CP-46](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-46), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/2)
    
  - Jira Task: CP-51 Stored valid email address in Firebase Authentication
    - [CP-51](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-51), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/7)
    
  - Jira Task: CP-28 Implement message sending functionality
     - [CP-28](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-28), [Bitbucket]()
  
  - Jira Task: CP-29 Create message notification system
     - [CP-29](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-29), [Bitbucket]()
  
  - Jira Task: CP-30 Implement message history retrieval
     - [CP-30](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-30), [Bitbucket]()
  
  - Jira Task: CP-31 Add message read/unread indicators
     - [CP-31](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-31), [Bitbucket]()   
    
  
- Trevor Courville: "Added profile page with editing capabilities and Firebase Session implementation"

  - Jira Task: CP-21 Add profile page, stora data in .json

    - [CP-21](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-21), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-21-implement-flask-routes-and-databas)
  - Jira Task: CP-20 Added edit profile page, formatted/styled nicely

    - [CP-20](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-20), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-20-design-the-user-interface-ui-that-)
  - Jira Task: CP-22 Add additional fields from edit profile page to .json

    - [CP-22](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-22), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-22-create-or-update-the-database-sche)
  - Jira Task: CP-15 Implemented session and user id into project

    - [CP-15](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-15), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-15-implement-session-management-syste)
  - Jira Task: CP-23 Added profile image upload/update to edit profile page

    - [CP-23](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-23), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-23-allow-users-to-upload-and-update-t)
  - Jira Task: CP-24 Implemented session and user id into project

    - [CP-24](https://cs3398-ganymede-f24.atlassian.net/jira/software/projects/CP/boards/1?selectedIssue=CP-24), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/commits/branch/CP-24-develop-a-feature-that-allows-user)
    
- Maitland Huffman: "Added Front end and backend for Marketplace"

  - Jira Task: CP-34 "Implement Listing Creation Form and Route"

    - [CP-34](https://cs3398-ganymede-f24.atlassian.net/browse/CP-34), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/branch/CP-34-implement-listing-creation-form)
  - Jira Task: CP-32 "Define table structure for listing"

    - [CP-32](https://cs3398-ganymede-f24.atlassian.net/browse/CP-32), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/branch/CP-32-define-table-structure-for-listing)
  - Jira Task: CP-38 "Implement Keyword Search Functionality"

    - [CP-38](https://cs3398-ganymede-f24.atlassian.net/browse/CP-38), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/branch/CP-32-define-table-structure-for-listing)
  - Jira Task: CP-49 "Configure Iniitial Flask Server Structure and Routing"

    - [CP-49](https://cs3398-ganymede-f24.atlassian.net/browse/CP-49), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/branch/CP-49-configure-initial-flask-server-str)
  - Jira Task: CP-52 "Post Front End"

    - [CP-52](https://cs3398-ganymede-f24.atlassian.net/browse/CP-52), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/branch/CP-52-post-front-end)


Sprint 2

- Chase Calodney: "Added wishlist system and rate limiting"

  - Jira Task: SCRUM-95 Create wishlist UI - Added buttons on posts and search bar
    - [SCRUM-95](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-95), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/41)
  
  - Jira Task: SCRUM-98 Backend for wishlist - Can now wishlist items and search specifically for those items on the marketplace
    - [SCRUM-98](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-98), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/46)
  
  - Jira Task: SCRUM-97 - Store wishlisted items in Firebase - Added wishlist array to users
    - [SCRUM-97](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-97), No merge needed
  
  - Jira Task: SCRUM-90 - Create login page - Created UI for logging in
    - [SCRUM-90](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-90), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/20)
  
  - Jira Task: SCRUM-70 - Redis storage for limiter - added Redis to store data from rate limiting
    - [SCRUM-70](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-70), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/31)
 
  - Jira Task: SCRUM-92 - Tests for login - Created unit tests to ensure proper login functionality
    - [SCRUM-92](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-92), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/37)
  
  - Jira Task: SCRUM-93 - Added security for users logging in - Added flask limiter to enforce a max number of possible login attempts per minute
    - [SCRUM-93](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-93), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/26)
  
  - Jira Task: SCRUM-91 - Database integrations with login - Added loginform to verify users logging in
    - [SCRUM-91](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-91), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/21)

- Jack Kammerer: "Improved UI, Added a Launch Page, and Attempted Deployment"

  - Jira Task: SCRUM-63 Implement TXST Color Scheme
    - [SCRUM-63](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-63), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/24)
    
  - Jira Task: SCRUM-64 Consistent UI
    - [SCRUM-64](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-64), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/32)
    
  - Jira Task: SCRUM-65 UI for Profile  
    - [SCRUM-65](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-65), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/43)
    
  - Jira Task: SCRUM-66 Add a Launch Page
    - [SCRUM-66](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-66), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/38)

  - Jira Task: SCRUM-69 Perform Usability Testing
    - [SCRUM-69](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-69), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/44)
    
  - Jira Task: SCRUM-71 Heroku Research
    - [SCRUM-71](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-71), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/25)

  - Jira Task: SCRUM-59 Set Up Bitbucket Pipeline for Heroku in respect to Firebase Deployment
    - [SCRUM-59](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-59), [Bitbucket]()
    
  - Jira Task: SCRUM-60 Configure Heroku in respect to Firebase CLI in Pipeline
    - [SCRUM-60](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-60), [Bitbucket]()
    
  - Jira Task: SCRUM-62 Monitor Pipeline for Errors 
    - [SCRUM-62](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-62), No Merge Needed
    
- Trevor Courville:

  - Jira Task: SCRUM-73 Design Database Schema for Category Listings
    - [SCRUM-73](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-73), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/30)
    
  - Jira Task: SCRUM-75 Allow Searching With Category Filter
    - [SCRUM-75](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-75), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/branch/SCRUM-75-allow-searching-with-category-f)
    
  - Jira Task: SCRUM-76 Create a Frontend Filter Interface
    - [SCRUM-76](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-76), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/branch/SCRUM-76-create-a-frontend-filter-interf)
    
  - Jira Task: SCRUM-77 Add Sort Functionality to Marketplace Display
    - [SCRUM-77](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-77), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/40)

  - Jira Task: SCRUM-79 Update the Database Schema to Link Listings with User Profiles
    - [SCRUM-79](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-79), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/22)
    
  - Jira Task: SCRUM-80 Create Profile Snippet Component for Displaying User Information
    - [SCRUM-80](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-80), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/29)

  - Jira Task: SCRUM-81 Separate Post Pages for Owner's Post and Viewing Other Posts
    - [SCRUM-81](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-81), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/45)
    
  - Jira Task: SCRUM-82 Test Profile Integration with Listings
    - [SCRUM-82](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-82), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/42)
    
  - Jira Task: SCRUM-83 Separate Profile Pages For User Profile and Viewing Profile
    - [SCRUM-83](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-83), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/23)

  - Jira Task: SCRUM-84 Implement "Clear Filter" Functionality
    - [SCRUM-84](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-84), No branch needed, done in SCRUM-76

- Maitland Huffman:

  - Jira Task: SCRUM-3 Category System
    - [SCRUM-3](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-3), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/27)
  - Jira Task: SCRUM 87 Post Deletion by Creator and Moderator
    - [SCRUME-101](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-87), [BitBucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/39)
  - Jira Task: SCRUM-86 Swipe Through Multiple Images
     - [SCRUM-86](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-86), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/34)
  - Jira task: SCRUM-37 Implement Sort Functionality for Listings
      -  [SCRUM-37](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-37), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/28)
  - Jira Task: SCRUM-101 Multiple pictures per post
    - [SCRUM-101](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-101), NO PULL REQUEST NEEDED
  - Jira task: SCRUM-85 Enlarge Listing Image on Click
    - [SCRUM-101](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-85), NO PULL REQUEST NEEDED
  
 Sprint 3

- Chase Calodney: Implemented ability for accounts to review other accounts and set up email verification
  - Jira Task: SCRUM-116 Fix user access - Fixed users being able to access certain pages
    - [SCRUM-116](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-116), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/58)
  
  - Jira Task: SCRUM-120 Set up verification check UI - Set up waiting page for users
    - [SCRUM-120](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-120), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/56)
  
  - Jira Task: SCRUM-119 Implement verification requests for new account creations - Send out emails to users when they create an account
    - [SCRUM-119](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-119), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/51)
  
  - Jira Task: SCRUM-118 Generate/store verification tokens - store collection of generated tokens in firebase
    - [SCRUM-118](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-118), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/50)
  
  - Jira Task: SCRUM-124 User rating - Added way for users to rate eachother
    - [SCRUM-124](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-124), [Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/69)

- Jack Kammerer: "Improved UI, Cleaned the Repository, and Deployed&Pipelined"
  - Jira Task: SCRUM-60 Configure Heroku in respect to Firebase CLI in Pipeline
    - [SCRUM-60](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-60), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/67)
    
  - Jira Task: SCRUM-103 Clean Up Repo
    - [SCRUM-103](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-103), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/55)
    
  - Jira Task: SCRUM-104 Menu Bar
    - [SCRUM-104](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-104), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/52)
    
  - Jira Task: SCRUM-121 Clean Up Marketplace Filters
    - [SCRUM-121](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-121), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/49)

  - Jira Task: SCRUM-122 Verification Background Image
    - [SCRUM-122](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-122), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/63)

- Maitland Hffman: Updated file handeling including rate limits for posts and size limits for pictures. As well as added ability for user to crop their pictures
  - Jira Task: SCRUM-105 Update profile Picture file upload to same as marketplace
    - [SCRUM-105](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-105),[Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/60)
  
  - Jira Task: SCRUM - 106 Enhance Picture Resolution and Cropping for Marketplace Images
    - [SCRUM-106](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-106),[Bitbucket](https://bitbucket.org/%7Bceb396e3-7172-4ccc-91a0-1462230975a1%7D/%7B753d125d-fa30-41a5-b7fc-87fd697da635%7D/pull-requests/62)
  
  - Jira Task: SCRUM - 108 Limit Number of Posts Per Account in Marketplace
    - [SCRUM-108](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-108) , [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/64)
- Trevor Courville: "Created messaging system and UI, added social links to profiles"
  - Jira Task: SCRUM-109 Add Social Links Implementation to Profiles
    - [SCRUM-109](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-60), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/48)

  - Jira Task: SCRUM-111 Design and Implement Messaging Database Schema
    - [SCRUM-111](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-111), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/59)

  - Jira Task: SCRUM-112 Create Messaging Interface in Flask
    - [SCRUM-112](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-112), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/57)

  - Jira Task: SCRUM-113 Fix various issues with messaging
    - [SCRUM-113](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-113), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/65)

  - Jira Task: SCRUM-114 Notification System
    - [SCRUM-114](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-114), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/66)

  - Jira Task: SCRUM-115 Test Privacy and Security
    - [SCRUM-115](https://cs3398-ganymede-fall24.atlassian.net/jira/software/projects/SCRUM/boards/1?selectedIssue=SCRUM-115), [Bitbucket](https://bitbucket.org/cs3398-ganymede-f24/ganymede-marketplace/pull-requests/70)

## TODO

To do (Sprint 1):

  - Login feature - Users need to be able to login to the accounts they've created.
  - DeployWebsite – Transitioning the application from local development to a live deployment.
  User Story: As a developer, I want to deploy the website so that it is no longer running locally, allowing users to access and interact 
  with it in a real-world environment. 
  - ImproveUI – Enhancing the website’s visual design and user experience.
  User Story: As a developer, I want to improve the overall UI of the site, including the homepage, buyer page, and general user experience, 
  to make the website look modern and presentable for users.
  - Attach profiles and listings together and/or implement categories for listings


To do (Sprint 2):

  - Messaging: Add messaging feature to the app for communication between buyers and sellers.
  - Payment System (maybe): Implement a payment service in order to provide users with a way to purchase listed items online.
  - Add the ability to edit posts by the user who created them
  - Get the website hosted on firebase 
  - add a user hierarchy / admin system
  
To do (Sprint 3):

 - Restructure the menu bar to be more modern.
 - Make the UI for filters more modern.  
 - Pipeline and Deploy the website.

To do (Sprint 4+):

 - Allow users to delete conversations/messages.
 - Provide moderator-style controls to delete disallowed posts/messages from the website rather than only through Firebase.

 

  
## Contact

Created by Trevor Courville(tcc92@txstate.edu), Jack Kammerer(ulp1@txstate.edu), Maitland Huffman(zzi1@txstate.edu), and Chase Calodney(eqd3@txstate.edu)
