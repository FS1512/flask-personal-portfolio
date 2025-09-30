from flask import Flask, render_template, request, flash, redirect, url_for, get_flashed_messages

app = Flask(__name__)
app.secret_key = "development_portfolio_production"

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')   
    phone = request.form.get('phone')
    message = request.form.get('message')

    if not name or not email or not phone or not message:
        flash("All fields are required!", 'error')
    
    else:
        print(f"\n--- NEW CONTACT SUBMISSION ---")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Message: {message}")
        print("-"*30 + "\n")

        flash(f'Thank you {name}, your message has been received!', 'success')

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)