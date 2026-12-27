# Distance Estimation

Am construit un instrument care estimează distanța până la o țintă după lățimea ei în pixeli.

<p align="center">
  <img src="assets/geometria-calibrarii.png" alt="Geometria calibrării" width="682">
</p>

<p align="center">
  <img src="assets/detectarea-indicatorului-stop.png" alt="Varianta cu indicator STOP" width="584">
</p>

## Configurare și utilizare

Așază un marker ArUco 6×6 la 50 cm de cameră și apasă C. Păstrează aceeași țintă și același zoom. Pentru un indicator STOP, furnizează clasificatorul cu `--cascade stop_data.xml`. Apasă Q pentru ieșire.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python main.py
```

## Verificare

Calibrare verificată numeric. O țintă cu jumătate din lățimea în pixeli dă distanța dublă.
