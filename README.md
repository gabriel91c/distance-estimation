# Distance Estimation

Estimate the distance to a known target from its apparent width in a webcam feed.

<p align="center">
  <img src="assets/geometria-calibrarii.png" alt="Calibration geometry" width="682">
</p>

<p align="center">
  <img src="assets/detectarea-indicatorului-stop.png" alt="Stop sign detection" width="584">
</p>

## Setup and usage

Place a 6×6 ArUco marker 50 cm from the camera and press C to calibrate. Keep the target and zoom unchanged. For a stop sign, supply a classifier with `--cascade stop_data.xml`. Press Q to quit.

From the project directory, run these commands in a Python 3.12 virtual environment.

```sh
python -m pip install -r requirements.txt
python main.py
```

## Test status

A numerical calibration check confirmed that halving the pixel width doubles the estimated distance.
