from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Default user
users = {
    "admin": {
        "password": "1234"
    }
}


@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))

    return f"Welcome {session['user']}! Login Successful."


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        print("Username:", username)
        print("Password:", password)
        print("Users:", users)

        if username in users and users[username]['password'] == password:
            session['user'] = username
            return redirect(url_for('home'))
        else:
            return "Invalid Credentials"

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)