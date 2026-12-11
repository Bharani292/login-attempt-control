# Login Attempt Control System

A secure login system with account lockout, salted password hashing, and logging.

## Features
- Passwords stored as salted hashes using pbkdf2_hmac (SHA256), NOT plain text
- Account locks for 5 minutes (300 seconds) after 3 failed attempts
- Failed attempt counter resets to 0 after successful login
- Same message "Invalid username or password." for unknown username and wrong password, so attacker cannot guess which exists
- Every login attempt is logged to login_attempts.log with timestamp, username and SUCCESS/FAILURE

## How to Run
1. Make sure Python 3 is installed
2. Run: python login.py
3. Test user will be created automatically:
   Username: bharani
   Password: Bharani123
4. Enter username and password when asked. Type 'exit' to quit.

## Files
- login.py - Main program
- users.json - Created automatically, stores salted hashes, attempts, lock time
- login_attempts.log - Created automatically, stores all login attempts

## Test Results
Tested on OnlineGDB:

Test 1 - Wrong password:
Username: bharani, Password: wrong123
Result: Invalid username or password. 2 attempts left.

Test 2 - Wrong password again:
Result: Invalid username or password. 1 attempts left.

Test 3 - Wrong password 3rd time:
Result: Account locked for 300 seconds.

Test 4 - Unknown username:
Result: Same message "Invalid username or password." - does not reveal user exists or not.

Test 5 - Correct password:
Username: bharani, Password: Bharani123
Result: Login SUCCESS! Welcome! Attempts reset to 0.
