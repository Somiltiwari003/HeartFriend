❤️ HeartFriend — Heart Disease Risk Prediction

HeartFriend is a machine-learning-based web application that predicts the likelihood of heart disease using various health and clinical parameters.

The application is built with Python, Streamlit, Pandas, Scikit-learn, and Logistic Regression. Users enter their health information through an interactive interface, and the trained machine-learning model generates a risk prediction.

⚠️ Disclaimer: HeartFriend is an educational machine-learning project and is not a medical diagnostic tool. Predictions should not be used as a substitute for professional medical advice or treatment.

🎯 Project Objective

The main objective of HeartFriend is to demonstrate how a trained machine-learning model can be integrated into a simple and interactive web application.

The application:

Collects health-related information from the user.
Converts categorical inputs into numerical features.
Scales required numerical features.
Loads a pre-trained Logistic Regression model.
Generates a prediction.
Displays the predicted heart-disease risk.

Workflow
User Input
    ↓
Data Preprocessing
    ↓
Categorical Encoding
    ↓
Feature Scaling
    ↓
Logistic Regression Model
    ↓
Prediction
    ↓
Risk Result

✨ Features
❤️ Heart disease risk prediction
🤖 Pre-trained Logistic Regression model
🖥️ Interactive Streamlit interface
📊 Numerical feature scaling
🔄 Automatic categorical feature encoding
📁 Pre-trained model and preprocessing files included
🎨 Custom-styled user interface
⚡ Fast local prediction
🔐 No database or API key required

🛠️ Technologies Used             Technology	Purpose
Python	                        Main programming language
Streamlit	                      Web application framework
Pandas	                        Data processing
Scikit-learn	                  Machine learning
Logistic Regression	            Classification model
Joblib	                        Loading saved ML files

📂 Project Structure
HeartFriend/
│
├── app.py
├── Logistic_heart.pkl
├── scaler.pkl
├── columns.pkl
└── README.md

app.py
Main Streamlit application containing:

User interface
Input collection
Data preprocessing
Feature encoding
Feature scaling
Model prediction
Result display

Logistic_heart.pkl
Saved Logistic Regression model used to generate predictions.

scaler.pkl
Saved scaler used to standardize numerical features before prediction.

columns.pkl
Contains the feature-column configuration expected by the trained model.

📋 Application Parameters

HeartFriend accepts the following parameters:

Parameter	             Type	      Available Values / Range	    Description
Age	                  Integer	          1–120	               User's age in years
Sex	                  Selection	        M / F	               User's sex
Chest Pain Type	      Selection  	  ATA / NAP / ASY / TA	   Type of chest pain
Resting BP	          Integer	          50–250	             Resting blood pressure
Cholesterol	          Integer	          50–700	             Cholesterol measurement
Fasting Blood Sugar	  Binary	          0 / 1	               Whether fasting blood sugar is above 120 mg/dl
Resting ECG	          Selection	    Normal / ST / LVH	       Resting electrocardiogram result
Maximum Heart Rate	  Integer	          50–250	             Maximum heart rate
Exercise Angina	      Selection        	Y / N	               Whether exercise-induced angina is present
Oldpeak	              Decimal	         0.0–10.0	             ECG-related measurement
ST Slope	           Selection	   Up / Flat / Down          Slope of the ST segment

🫀 Parameter Details
Age            
The user's age in years.

Range: 1 – 120
Default: 25

Sex
M → Male
F → Female


Internally converted into a numerical feature for the model.

Chest Pain Type
Code	Meaning
ATA	Atypical Angina
NAP	Non-Anginal Pain
ASY	Asymptomatic
TA	Typical Angina
Resting Blood Pressure

Blood pressure measured while the person is resting.

Range: 50 – 250
Default: 120

Cholesterol

Cholesterol measurement supplied to the model.

Range: 50 – 700
Default: 200

Fasting Blood Sugar

Indicates whether fasting blood sugar is greater than 120 mg/dl.

0 → No
1 → Yes

Resting ECG
Value	Meaning
Normal	Normal ECG
ST	ST-T wave abnormality
LVH	Left ventricular hypertrophy
Maximum Heart Rate

Maximum heart rate achieved during the relevant test.

Range: 50 – 250
Default: 150

Exercise-Induced Angina
Y → Present
N → Not Present

Oldpeak

Numerical ECG-related feature.

Range: 0.0 – 10.0
Default: 1.0

ST Slope
Up
Flat
Down

🧠 Machine Learning Model

HeartFriend uses Logistic Regression for binary classification.

The model is already trained and stored in:

Logistic_heart.pkl


The application does not train the model every time it starts.

Preprocessing

Before prediction, the application:

Collects user input.
Encodes categorical values.
Creates a Pandas DataFrame.
Matches the expected columns from columns.pkl.
Adds missing expected columns with 0.
Scales numerical features using scaler.pkl.
Sends the processed data to the Logistic Regression model.
Numerical Features Scaled
Age
RestingBP
Cholesterol
MaxHR
Oldpeak

📊 Prediction Results

The model generates a binary prediction.

Prediction = 1
⚠️ High Risk Detected


The application indicates that the model predicts a higher likelihood of heart disease.

Prediction = 0
✅ Low Risk Detected


The application indicates that the model predicts a lower likelihood of heart disease.

These results represent machine-learning predictions and do not confirm or rule out the presence of heart disease.

⚙️ Requirements
Software Requirements

Before running the application, install:

Python 3.9 or higher
Git
A modern web browser

Check Python:

python --version


Check Git:

git --version

📦 Python Dependencies

The project requires the following Python packages:

streamlit
pandas
joblib
scikit-learn


You can create a requirements.txt file containing:

streamlit
pandas
joblib
scikit-learn


Then install all dependencies with:

pip install -r requirements.txt

Note: If you are cloning the current repository and requirements.txt is not present, create it using the contents above.

🚀 Installation & Setup
1. Clone the Repository
git clone https://github.com/Somiltiwari003/HeartFriend.git


Move into the project directory:

cd HeartFriend

2. Create a Virtual Environment
Windows
python -m venv venv


Activate it:

venv\Scripts\activate

macOS / Linux
python3 -m venv venv


Activate it:

source venv/bin/activate

3. Install Dependencies

If requirements.txt exists:

pip install -r requirements.txt


Otherwise:

pip install streamlit pandas joblib scikit-learn

4. Verify Required Files

Make sure the project contains:

HeartFriend/
│
├── app.py
├── Logistic_heart.pkl
├── scaler.pkl
├── columns.pkl
└── README.md


The three .pkl files are required for the application to work.

▶️ Running the Application

Start the Streamlit application:

streamlit run app.py


After starting, Streamlit will provide a local URL similar to:

http://localhost:8501


Open this URL in your browser.

🪟 Complete Windows Setup

For Windows users, the complete process is:

git clone https://github.com/Somiltiwari003/HeartFriend.git
cd HeartFriend

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py


If requirements.txt is not available:

pip install streamlit pandas joblib scikit-learn

🍎 Linux / macOS Setup
git clone https://github.com/Somiltiwari003/HeartFriend.git
cd HeartFriend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

streamlit run app.py

❌ Troubleshooting
ModuleNotFoundError

Example:

ModuleNotFoundError: No module named 'streamlit'


Install the dependencies:

pip install -r requirements.txt

or:

pip install streamlit pandas joblib scikit-learn

FileNotFoundError: Logistic_heart.pkl

Make sure:

Logistic_heart.pkl is present in the same directory as app.py.

FileNotFoundError: scaler.pkl

Make sure:

scaler.pkl exists in the project directory.

FileNotFoundError: columns.pkl

Make sure:

columns.pkl exists in the project directory.

Feature/Model Compatibility Error

The following files must belong to the same trained model:

Logistic_heart.pkl
scaler.pkl
columns.pkl


Do not replace one of these files with an unrelated model, scaler, or column configuration.

🔐 Environment Variables

HeartFriend currently does not require environment variables.

There is:

No MongoDB database
No API key
No external API
No .env configuration required

All required machine-learning files are included locally in the repository.

🔮 Future Improvements

Possible improvements include:

📊 Display prediction probability
📈 Add charts and visualizations
📜 Add prediction history
👤 Add user authentication
📱 Improve mobile responsiveness
🧪 Add model evaluation metrics
🤖 Compare multiple machine-learning algorithms
☁️ Deploy the application online
🔒 Add stronger privacy and security controls
⚠️ Medical Disclaimer

HeartFriend is created for educational and demonstration purposes.

The prediction generated by this application:

Is not a medical diagnosis.
Does not guarantee that a person has or does not have heart disease.
Should not be used for emergency decisions.
Should not replace professional medical consultation.
Should not be used to determine medication or treatment.

If you have health concerns or symptoms, consult a qualified healthcare professional.

🤝 Contributing

Contributions and suggestions are welcome.

Fork the repository
git clone https://github.com/Somiltiwari003/HeartFriend.git

Create a new branch
git checkout -b feature/new-feature

Make your changes

Update the application, documentation, UI, or machine-learning components.

Commit your changes
git add .
git commit -m "Add new feature"

Push your branch
git push origin feature/new-feature


Then create a Pull Request on GitHub.

👨‍💻 Author

Somil Tiwari

GitHub:
https://github.com/Somiltiwari003

Project Repository:
https://github.com/Somiltiwari003/HeartFriend

⭐ Support

If you find this project useful:

⭐ Star the repository
🍴 Fork the project
🐛 Report bugs
💡 Suggest improvements
🤝 Contribute to the project
❤️ HeartFriend

A simple machine-learning application that demonstrates how clinical data can be processed and used with a trained classification model to provide a heart-disease risk prediction.

Python
   +
Streamlit
   +
Pandas
   +
Scikit-learn
   +
Logistic Regression
   ↓
❤️ HeartFriend
