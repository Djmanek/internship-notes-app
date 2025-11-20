from app import create_app

app = create_app()

@app.route("/")
def index():
    return "Backend is running"

for rule in app.url_map.iter_rules():
    print(rule)

if __name__ == "__main__":
    app.run(debug=True)