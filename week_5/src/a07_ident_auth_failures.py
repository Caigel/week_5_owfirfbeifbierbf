# Vulnerable code
'''
@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form['email']
    new_password = request.form['new_password']
    user = User.query.filter_by(email=email).first()
    user.password = new_password
    db.session.commit()
    return 'Password reset'

'''

# Fixed code

from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from flask import abort, request
from werkzeug.security import generate_password_hash

serializer = URLSafeTimedSerializer("APP_SECRET_KEY")

@app.post("/request-password-reset")
def request_password_reset():
    email = request.form["email"]
    user = User.query.filter_by(email=email).first()

    # Always respond the same to avoid account enumeration
    if user:
        token = serializer.dumps(user.id)
        # send_email(user.email, link=f"https://example/reset?token={token}")
    return "If that account exists, a reset link has been sent."

@app.post("/reset-password")
def reset_password():
    token = request.form["token"]
    new_password = request.form["new_password"]

    try:
        user_id = serializer.loads(token, max_age=3600)  # 1 hour expiry
    except (BadSignature, SignatureExpired):
        abort(400)

    user = User.query.get(user_id)
    user.password_hash = generate_password_hash(new_password)
    db.session.commit()
    return "Password updated."
