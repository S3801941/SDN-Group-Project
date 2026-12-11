def main():
    from src.app import app
    app.run(host="0.0.0.0", port=5000, debug=False)

if __name__ == "__main__":
    main()