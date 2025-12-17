# Vulnerable code sample
'''
@app.route('/account/<user_id>')
def get_account(user_id):
    user = db.query(User).filter_by(id=user_id).first()
    return jsonify(user.to_dict())
'''

# Secure code

from flask import abort
from flask_login import login_required, current_user

@app.route('/account/<int:user_id>')
@login_required
def get_account(user_id):
    # Only allow: self OR admin
    if current_user.role != "admin" and current_user.id != user_id:
        abort(403)

    user = db.query(User).filter_by(id=user_id).first()
    if not user:
        abort(404)

    # Return only what's needed (least privilege / least data)
    return jsonify({"id": user.id, "email": user.email, "username": user.username})
