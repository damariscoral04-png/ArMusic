from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def musica():
    # Tu lista de canciones, pero ahora con más detalles para el diseño
    canciones = [
        {"id": 1, "titulo": "body to body", "artista": "BTS", "duracion": "3:05"},
        {"id": 2, "titulo": "Ya Baba", "artista": "Nora Fatehi", "duracion": "3:53"},
        {"id": 3, "titulo": "Moya", "artista": "Lngshot", "duracion": "4:12"},
        {"id": 4, "titulo": "HOTEL LOBBY", "artista": "TOBII", "duracion": "3:09"}
    ]
    return render_template('index.html', canciones=canciones)

if __name__ == '__main__':
    app.run()