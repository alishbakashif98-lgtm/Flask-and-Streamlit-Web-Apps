# Flask & Streamlit Web Apps

Hands-on practice applications and REST APIs built with **Flask** and **Streamlit**, covering backend routing, HTML templating, HTTP request handling, and basic machine learning classification interfaces.

---

## Repository Structure

### 1. `15-Flask/` — Backend Routing & REST APIs
* `app.py` & `main.py` — Core Flask application setup, URL routing, and dynamic page rendering
* `getpost.py` — Handling HTML form submissions using HTTP `GET` and `POST` methods
* `jinja.py` — Dynamic data rendering using Jinja2 template syntax (`templates/` folder)
* `api.py` & `sample.json` — Building a lightweight RESTful API with CRUD endpoints (`GET`, `POST`, `PUT`, `DELETE`)

### 2. `16-Streamlit/` — Data & ML Web Interfaces
* `app.py` — Basic Streamlit layout, text elements, and DataFrame display
* `widgets.py` — Interactive input controls (sliders, selectboxes, text inputs, file uploaders) with `sampledata.csv`
* `classification.py` — Interactive Iris flower species prediction app powered by a Random Forest Classifier

### 3. `Mini-Projects/` — Beginner Practice Apps
* **`Streamlit/bill_splitter/`** (`app.py`) — Simple bill splitter app using a number input box and a slider
* **`flask/marks_checker/`** (`app.py` & `templates/index.html`) — Basic pass/fail marks checker using an HTML form, Flask routing, and Jinja2

---

## Tech Stack
* **Frameworks:** Flask, Streamlit
* **Data & ML:** Pandas, NumPy, Scikit-Learn
* **Frontend Templating:** HTML5, Jinja2

---

## How to Run Locally

1. **Clone the repository and install dependencies:**
```bash
git clone https://github.com/alishbakashif98-lgtm/Flask-and-Streamlit-Web-Apps.git
cd Flask-and-Streamlit-Web-Apps
pip install -r requirements.txt
```

2. **Run a Flask app:**
```bash
cd 15-Flask/flask
python app.py
```

3. **Run a Streamlit app:**
```bash
cd 16-Streamlit
streamlit run classification.py
```

4. **Run the Mini-Projects:**
```bash
# Streamlit Bill Splitter
cd Mini-Projects/Streamlit/bill_splitter
streamlit run app.py

# Flask Marks Checker
cd Mini-Projects/flask/marks_checker
python app.py
```
