import hashlib
import hmac
import os
import time
import json
from datetime import datetime

MAX_ATTEMPTS = 3
LOCK_TIME = 300
USERS_FILE = "users.json"
LOG_FILE = "login_attempts.log"

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)
    hash_val = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt, hash_val

def create_user(username, password):
    salt, hash_val = hash_password(password)
    users = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            users = json.load(f)
    users[username] = {"salt": salt.hex(), "hash": hash_val.hex(), "attempts": 0, "locked_until": 0}
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def log_attempt(username, success):
    with open(LOG_FILE, 'a') as f:
        status = "SUCCESS" if success else "FAILURE"
        f.write(f"{datetime.now()} | User: {username} | {status}\n")

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, 'r') as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def login(username, password):
    users = load_users()
    GENERIC_MSG = "Invalid username or password."
    if username not in users:
        log_attempt(username, False)
        print(GENERIC_MSG)
        return False
    user = users[username]
    if time.time() < user["locked_until"]:
        remaining = int(user["locked_until"] - time.time())
        print(f"Account locked! Try again after {remaining} seconds.")
        log_attempt(username, False)
        return False
    salt = bytes.fromhex(user["salt"])
    stored_hash = bytes.fromhex(user["hash"])
    _, check_hash = hash_password(password, salt)
    if hmac.compare_digest(check_hash, stored_hash):
        print("Login SUCCESS! Welcome!")
        user["attempts"] = 0
        save_users(users)
        log_attempt(username, True)
        return True
    else:
        user["attempts"] += 1
        left = MAX_ATTEMPTS - user["attempts"]
        log_attempt(username, False)
        if user["attempts"] >= MAX_ATTEMPTS:
            user["locked_until"] = time.time() + LOCK_TIME
            print(f"Too many failed attempts! Account locked for {LOCK_TIME} seconds.")
        else:
            print(GENERIC_MSG + f" {left} attempts left.")
        save_users(users)
        return False

print("=== Login Attempt Control System ===")
if not os.path.exists(USERS_FILE):
    print("Creating test user: bharani / Bharani123")
    create_user("bharani", "Bharani123")

while True:
    u = input("\nUsername (or 'exit'): ")
    if u == "exit":
        break
    p = input("Password: ")
    if login(u, p):
        break
