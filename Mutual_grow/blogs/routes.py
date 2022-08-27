from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from datetime import datetime
import os
from Mutual_grow import db


posts = Blueprint('posts', __name__)


@posts.route("/users_posts")
def users_posts():
    if ('user_in' in session):
        if request.method == "POST":
            title = request.form.get("title")
            description = request.form.get("disc")
            f = request.files['file1']
            f.save(os.path.join('static/images/posts', f.filename))
            image = f.filename
            #user_post_data = Posts.query.filter_by(email=session['user']).first()
            #content = Posts(title=title,content=description,image=image,user_id=user_post_data.id)
            #db.session.add(content)
            #db.session.commit()
            return redirect("/users_posts")
    else:
        return redirect("/login")
    return render_template('posts.html', title='posts')