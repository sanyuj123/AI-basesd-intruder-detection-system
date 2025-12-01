# Demo Intruder Detection — Local run instructions

This workspace contains a Flask app that demonstrates face/mask detection + visitor recognition. I've made a small change to enable a server-side default model so clients can discover and use `raptor-mini` (Preview) as the default model for inference requests.

What I added/changed (to make the app runnable and to enable Raptor mini defaults):

- Server configuration variable `DEFAULT_MODEL` — defaults to `raptor-mini` (can be overridden with env var `DEFAULT_MODEL`)
- A lightweight `/api/config` endpoint that returns server defaults (including default model and whether a mask model is loaded)
- A mock inference endpoint `/api/mock_infer` that demonstrates how clients can pass the model name (header `X-Model-Name`) and returns the chosen model + payload
- The mask detector model load is now optional — app will start even if `mask_detector.h5` or `mask_detector.model` are missing

Run locally (Python 3.11.0):

1. Activate your virtual environment

```powershell
& "C:/demo intruder detection/.venv/Scripts/Activate.ps1"
```

2. Install dependencies (if not already installed):

```powershell
& "C:/demo intruder detection/.venv/Scripts/python.exe" -m pip install -r requirements.txt
```

3. Run the Flask app:

```powershell
& "C:/demo intruder detection/.venv/Scripts/python.exe" app.py
```

4. In a separate shell, test the sample client which demonstrates discovery and using the default model:

```powershell
& "C:/demo intruder detection/.venv/Scripts/python.exe" sample_client.py
```

Notes:
- To change the server default model (for all clients), set the `DEFAULT_MODEL` env var before starting the server.
- The project still expects camera and some model files for full functionality. These are optional for starting the app and testing the default-model configuration.
