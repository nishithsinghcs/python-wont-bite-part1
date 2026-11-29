# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# 5. The while Loop — Repeat Until a Condition Is False

# --- setup (not printed in the book): a safe check_password() for the loop to call ---
import hashlib
import hmac

STORED_HASH = hashlib.sha256(b"correct horse battery staple").hexdigest()


def check_password(password):
    """Compare hashes, never plain text (see the NOTE in this section)."""
    attempt = hashlib.sha256(password.encode()).hexdigest()
    return hmac.compare_digest(attempt, STORED_HASH)
# --- book example starts here ---

attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Enter password: ")
    if check_password(password):
        print("Access granted.")
        break
    attempts += 1
else:
    print("Too many failed attempts.")


# verify: stdin 'wrong\nstill wrong\nnope\n'
