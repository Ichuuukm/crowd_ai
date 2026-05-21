# Crowd AI

AI-powered crowd monitoring and heatmap visualization system built using Python, OpenCV, and Django.

## Overview

Crowd AI is a real-time crowd analysis system that processes video input and generates visual heatmaps to monitor crowd density and movement patterns. The project uses computer vision techniques with OpenCV and integrates with Django for backend support.

---

## Features

- Real-time crowd monitoring
- Heatmap generation
- Video frame processing
- OpenCV-based visualization
- AI-assisted crowd analysis
- Django backend integration
- Real-time display window

---

## Technologies Used

- Python
- OpenCV
- NumPy
- Django
- Git & GitHub

---

## Project Structure

```text
crowd_ai/
│
├── manage.py
├── requirements.txt
├── README.md
├── crowd_ai/
├── templates/
├── static/
└── ...
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ichuuukm/crowd_ai.git
```

### 2. Move into the project directory

```bash
cd crowd_ai
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Run Django server

```bash
python manage.py runserver
```

### Run AI heatmap detection

```bash
python heatmap.py
```

---

## Heatmap Visualization

The system generates real-time heatmaps using OpenCV color mapping techniques:

- Red → High crowd density
- Blue → Low crowd density

---

## Future Improvements

- Deep learning-based crowd detection
- Person counting
- Density prediction analytics
- Web dashboard
- Alert and notification system
- Cloud deployment

---

## Screenshots

Add project screenshots here.

Example:

```text
screenshots/output.png
```

---

## Author

### Muhammad Irfan

- GitHub: https://github.com/Ichuuukm
- LinkedIn: https://www.linkedin.com/in/muhammed-irfan-0a60712b3

---

## License

This project is open-source and available under the MIT License.
