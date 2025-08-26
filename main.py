from flask import Flask , render_template , send_from_directory , request
import os
app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html' , name='Mayur Patil')

@app.route("/about")
def about():
    return render_template('about.html' , name='Mayur Patil')

@app.route("/menu")
def menu():
    return render_template('menu.html' , name='Mayur Patil')

@app.route("/contact", methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get("name")
        email = request.form.get("email")
        subject = request.form.get("subject")
        message = request.form.get("message")

        print("Name:", name)
        print("Email:", email)
        print("Subject:", subject)
        print("Message:", message)

    return render_template('contact.html' , name='Mayur Patil')

@app.route("/team")
def team():
    return render_template('team.html' , name='Mayur Patil')

@app.route("/feature")
def feature():
    return render_template('feature.html' , name='Mayur Patil')

@app.route("/blog")
def blog():
    return render_template('blog.html' , name='Mayur Patil')

@app.route("/testimonial")
def testimonial():
    return render_template('testimonial.html' , name='Mayur Patil')

@app.route("/404")
def page_not_found():
    return render_template('404.html' , name='Mayur Patil')



# Serve files from templates/ (not recommended, but temporary fix)
@app.route('/templates/<path:filename>')
def custom_static(filename):
    return send_from_directory(os.path.join(app.root_path, 'templates'), filename)

if __name__ == '__main__':
    app.run(debug=True)