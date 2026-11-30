"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "ee0069d818daa7d67dc446f7796618d4"
GRADE_HASH = "d10bca231c71cf5eb8f58bba15466712c418feebbef0f4730f0aa118fdf5585a"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
