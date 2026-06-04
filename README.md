# Network Intrusion Detection API

A Python-based machine learning project for detecting suspicious network connections.

The project generates synthetic network traffic data, trains a machine learning model and exposes the trained model through a FastAPI REST API.

## Features

* Synthetic network traffic dataset generation
* Machine learning model training with Scikit-learn
* Random Forest classifier
* Model evaluation using accuracy, precision, recall, F1-score and confusion matrix
* Saved model using Joblib
* FastAPI REST API for predictions
* Interactive Swagger UI documentation
* Defensive cybersecurity use case

## Project Structure

```text
network-intrusion-detection-api/
├── api/
│   ├── __init__.py
│   └── main.py
├── data/
│   ├── generate_dataset.py
│   └── network_traffic.csv
├── models/
│   └── intrusion_detection_model.pkl
├── screenshots/
│   ├── swagger-overview.png
│   └── predict-suspicious.png
├── src/
│   ├── __init__.py
│   └── train_model.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Random Forest
* Joblib
* FastAPI
* Uvicorn
* Pydantic

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Generate Dataset

```bash
python data/generate_dataset.py
```

This creates the synthetic network traffic dataset:

```text
data/network_traffic.csv
```

The dataset contains simplified network connection features such as protocol, service, byte counts, failed login attempts, connection count and same-service rate.

## Train Model

```bash
python src/train_model.py
```

This trains a Random Forest classifier and saves the trained model to:

```text
models/intrusion_detection_model.pkl
```

The training script prints evaluation metrics such as:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion matrix

## Run API

Start the FastAPI application:

```bash
python -m uvicorn api.main:app --reload
```

Open Swagger UI in the browser:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### GET `/`

Returns a simple status message.

Example response:

```json
{
  "message": "Network Intrusion Detection API is running."
}
```

### POST `/predict`

Classifies a network connection as normal or suspicious.

Example request:

```json
{
  "duration": 20,
  "protocol": "tcp",
  "service": "ssh",
  "src_bytes": 9000,
  "dst_bytes": 100,
  "failed_logins": 5,
  "connection_count": 150,
  "same_srv_rate": 0.2
}
```

Example response:

```json
{
  "prediction": 1,
  "label": "Suspicious"
}
```

A normal connection may return:

```json
{
  "prediction": 0,
  "label": "Normal"
}
```

## Screenshots

### Swagger UI

![Swagger UI](screenshots/swagger-overview.png)

### Suspicious Prediction

![Suspicious Prediction](screenshots/predict-suspicious.png)

## Security Context

Intrusion detection is an important part of defensive cybersecurity. Network traffic can contain patterns that indicate suspicious behavior, such as repeated failed login attempts, unusual byte ratios or a high number of connections.

This project demonstrates a basic machine learning approach for classifying network connections as normal or suspicious.

The project is defensive and educational. It does not perform attacks, exploit vulnerabilities or modify any system configuration.

## How the Model Works

The project uses synthetic network traffic data with a binary label:

```text
0 = Normal
1 = Suspicious
```

The model is trained on categorical and numerical features.

Categorical features:

* `protocol`
* `service`

Numerical features:

* `duration`
* `src_bytes`
* `dst_bytes`
* `failed_logins`
* `connection_count`
* `same_srv_rate`

Categorical values are encoded using OneHotEncoder, while numerical values are passed directly into the model pipeline.

A Random Forest classifier is used for classification.

## Example Suspicious Patterns

A connection may be classified as suspicious when it shows patterns such as:

* Many failed SSH login attempts
* High connection count with low same-service rate
* Very high source bytes with very low destination bytes

These simplified patterns are used to simulate typical anomaly indicators in network traffic.

## Limitations

This project is for educational purposes and does not represent a production-ready intrusion detection system.

Current limitations:

* The dataset is synthetically generated
* The model is trained on simplified network traffic features
* The API does not monitor live network traffic
* The system does not block malicious traffic automatically
* The model should not be used for real security decisions without real-world validation

## Future Improvements

Possible future improvements:

* Use a real intrusion detection dataset
* Add more network traffic features
* Add Docker support
* Add unit tests
* Add API authentication
* Add model versioning
* Add a frontend dashboard
* Add real-time log or traffic monitoring
* Add CSV or JSON batch prediction support
* Add GitHub Actions for automated testing

## Disclaimer

This project is intended for educational and defensive security purposes only.
