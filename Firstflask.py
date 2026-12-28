from flask import Flask, jsonify

# This creates the "Application" (the office)
app = Flask(__name__)

# This is your first API "Endpoint" (the menu item)
# When you visit the main address '/', the API triggers this function
@app.route('/')
def home():
    return "Welcom to the API Home!"

# This is a second "Endpoint"
# When you visit '/status', it gives you a different answer
@app.route('/user')
def get_user():
    user_data = {
            "Name": "Nasrin",
            "Age": 16,
            "goal": "Backend Developer",
            "status": "Learning fast! "
    }
    return jsonify(user_data)

if __name__ == '__main__':
    # This tells the backend to start listening for requests
    # host='0.0.0.0' allows it to be seen on your local network
    app.run(host='0.0.0.0', port=5000)