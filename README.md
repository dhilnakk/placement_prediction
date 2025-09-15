# Student Placement Prediction App

This is a simple Streamlit app that allows users to input academic-related data for placement or analysis purposes. Users can either upload a CSV file with the required data or fill the data manually using input fields.

## Features

*	Download a CSV template to fill academic data.
*	Upload a CSV file and automatically process the data.
*	Alternatively, fill the data manually through a form.
*	Data validation for required columns and input ranges.
*	Handles single data row.

## Technologies Used

*	Python
*	Streamlit
*	Pandas
*	NumPy
*	AWS

## How to Run Locally

### Prerequisites
- Python 3.x installed
- `pip` for package management

### Install dependencies
You can install them using:

    pip install -r requirements.txt

### How to run

    streamlit run app.py

## How to Use

* Open the app in your browser when Streamlit starts.
* Choose between Upload CSV file or Fill manually.
* If uploading CSV:
  * Download the template.
  * Fill it with data.
  * Upload it back to the app.
* If filling manually:
  * Enter values in the fields.
* Submit the data.
* The processed data will be displayed and ready for further use.

## File Structure
├── app.py                  # Main Streamlit application

├── Model.ipnp              # Training model

├── requirements.txt        # List of dependencies

├── README.md               # Documentation file



