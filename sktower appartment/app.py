from flask import Flask, render_template, request, flash, redirect, url_url_for

app = Flask(__name__)
app.secret_key = "sktower_secret_key" # Required for flashing messages

# Data: In a real app, this would come from a Database (SQLite/PostgreSQL)
ROOMS = [
    {
        "id": 1,
        "name": "King Studio",
        "price": 36,
        "features": ["Kitchenette", "Balcony", "WiFi", "City View"],
        "image": "studio.jpg"
    },
    {
        "id": 2,
        "name": "Executive 1-Bedroom",
        "price": 55,
        "features": ["Separate Living Area", "Full Kitchen", "Washing Machine"],
        "image": "one-bed.jpg"
    },
    {
        "id": 3,
        "name": "Luxury 2-Bedroom",
        "price": 90,
        "features": ["2 Bathrooms", "Dining Area", "Pool Access"],
        "image": "two-bed.jpg"
    }
]

@app.route('/')
def home():
    return render_template('index.html', rooms=ROOMS)

@app.route('/book', methods=['POST'])
def book():
    name = request.form.get('name')
    email = request.form.get('email')
    room_choice = request.form.get('room')
    
    # Logic to save to DB or send email would go here
    flash(f"Thank you {name}! Your inquiry for the {room_choice} has been received.")
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)