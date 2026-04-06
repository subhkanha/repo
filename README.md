## CRUD Flow
### User Management
1. **Login**: Only registered users can access the dashboard.
2. **Dashboard**: Displays a list of users.
3. **Edit User**: Click "Edit" to update username or email.
4. **Delete User**: Click "Delete" to remove a user.
### Student Management
1. **Navigate**: Click "Students" in the navbar (visible only for logged-in users).
2. **Add Student**: Fill out student details and submit.
3. **View Students**: See all students in a table.
4. **Edit Student**: Update student details via "Edit" button.
5. **Delete Student**: Remove a student via "Delete" button.
> All student CRUD operations are protected; only authenticated users can perform them

### Role logic
This application implements a Role-Based Access Control (RBAC) system to ensure secure and organized data management. Instead of assigning permissions to every individual student, access is managed through predefined functional roles.
# how it work
 The system follows the Principle of Least Privilege (PoLP), ensuring users only have access to the data and actions necessary for their role.
1.User Identity: Handled via Django’s authentication system, with passwords hashed and verified using Werkzeug Security (generate_password_hash and check_password_hash) for industry-standard protection.
2.Role Assignment: Upon account creation or administrative update, each user is assigned a specific role
3.Access Verification: Before any view or API endpoint is executed, the system checks the user's role against the required permissions for that action.
## Security Features
1.Password Hashing: We use Werkzeug’s PBKDF2 with SHA256 iterations to protect against rainbow table and brute-force attacks.
2.Session Management: Django's built-in session framework tracks authenticated states securely.
3.Data Isolation: Students are restricted to managing only their own data records, preventing unauthorized cross-user access.
# api endpoints
This application provides a RESTful interface for managing student data. All endpoints use JSON for requests and responses, secured by Role-Based Access Control to ensure students only interact with their authorized data.
# Authentication & Security
Content-Type: application/json
Security: Passwords are encrypted using Werkzeug PBKDF2 hashing.
Authorization: Access is restricted based on the user's session role.
# security flow 
 # Authentication & Session Management
 The application uses Stateful Session Management to track user activity and enforce security boundaries.
No Plaintext Passwords: User passwords are never stored in the database. We utilize Werkzeug’s pbkdf2:sha256 hashing algorithm.
Registration: Passwords are salted and hashed using generate_password_hash.
Login: Incoming credentials are verified against stored hashes using check_password_hash.
# Session Lifecycle:
Upon login, a secure, encrypted session cookie is issued to the browser.
The server validates this session on every request to ensure the user is still active.
Logging out immediately invalidates the session server-side.
# Dashboard Access Control (RBAC)
Access to dashboards is strictly partitioned based on the user's assigned role.
# Student Dashboard
Access Level: Restricted to personal data only.
Scope: Students can only Create, Read, Update, or Delete (CRUD) records associated with their own user_id.
Redirection: If a regular user attempts to access the /admin/ path, the system triggers a 403 Forbidden error or redirects them back to their personal dashboard.
# Admin Dashboard
Access Level: Global system oversight.
Scope: Admins have elevated privileges to view all student metrics, manage all user accounts, and modify roles.
Security Layer: Protected by a dedicated Django @user_passes_test or custom middleware decorator that verifies the is_admin flag before rendering the view.
# Security Workflow Diagram
Request: User hits an endpoint (e.g., /api/student/update/5).
Session Check: Middleware verifies if the user has an active, valid session.
Fail: Redirect to Login.
Role Verification: The system checks the user's role.
If Student: Checks if the requested ID (5) matches the logged-in User ID.
If Admin: Grants access to any ID.
Execution: If both checks pass, the JSON data is processed; otherwise, an unauthorized response is returned.
