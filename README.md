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
 ### Security Flow
1. The application prioritizes data integrity and secure access through a multi-layered security approach:

2. Password Hashing: Instead of storing plain-text passwords, the system utilizes the Werkzeug security library for high-entropy password hashing and verification.

3. Authentication: Users must authenticate via the login_user function to receive a session or token.

4. Integrity: All inputs are validated at the model and serializer levels to prevent injection and malformed data entry.

### Role Logic (RBAC)
1.Access to resources is determined by a Role-Based Access Control system. This ensures that users only interact with data they are authorized to see.

2. Admin: Full access to the dashboard, user records, and system configurations.

3. Editor/Manager: Can view and update specific records but cannot delete users or change system settings.

4. User: Restricted to managing their own profile and basic read-only access to authorized public data.

5. The logic is enforced using custom Django decorators or middleware that check the user.role attribute before allowing a view function to execute.
