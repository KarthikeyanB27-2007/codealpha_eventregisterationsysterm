from flask import Flask, render_template, request

app = Flask(__name__)

# Store registrations in memory
registrations = []

@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        event = request.form['event']
        registrations.append({
            'name': name,
            'event': event
        })
    return render_template('index.html', registrations=registrations)

if __name__ == '__main__':
    app.run(debug=True)
