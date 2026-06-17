# PhishGuard: Machine Learning-Based Phishing Email Detection

## Project Overview

PhishGuard is an academic prototype for phishing email detection built as a professional Streamlit web application. The project demonstrates how email text can be cleaned, vectorised using TF-IDF, and classified with a trained supervised machine learning model to identify phishing messages.

This system is developed as an MSc final year project by Krusha Nasit. It is designed to support email security awareness and decision-making by providing an interactive interface for real-time message classification.

## Key Features

- Interactive Streamlit web application with a modern UI
- Email text cleaning and preprocessing
- TF-IDF feature extraction for text classification
- Trained machine learning model used for phishing detection
- Live prediction with confidence score
- Model evaluation dashboard with performance figures
- Built-in guidance and security advice for users

## Project Components

The project contains the following main components:

- `phishing-detection-app/app.py`: The Streamlit app source code with full user interface, navigation, and prediction logic.
- `phishing-detection-app/requirements.txt`: Required Python packages for running the application.
- `phishing-detection-app/phishing_model.pkl`: Serialized trained machine learning model used for prediction.
- `phishing-detection-app/tfidf_vectorizer.pkl`: Saved TF-IDF vectorizer used to convert email text into numerical features.
- `phishing-detection-app/model_metadata.pkl`: Optional metadata file for model information and best model details.
- `phishing-detection-app/model_performance_results.csv`: Evaluation results table used on the model results page.
- `phishing-detection-app/figure_1_class_distribution.png`: Class distribution figure for dataset analysis.
- `phishing-detection-app/figure_2_model_performance_comparison.png`: Model comparison performance plot.
- `phishing-detection-app/figure_3_confusion_matrix.png`: Confusion matrix visualisation.
- `phishing-detection-app/figure_4_roc_curve.png`: ROC curve for the selected model.

## Application Workflow

The application follows a clear end-to-end workflow:

1. The user enters or pastes email content into the interface.
2. The text is cleaned using custom preprocessing rules, such as lowercasing, URL replacement, email masking, HTML tag removal, number replacement, punctuation removal, and whitespace normalization.
3. The cleaned email text is transformed into numerical features using a TF-IDF vectorizer.
4. The trained machine learning model predicts whether the email is phishing or legitimate.
5. The result is displayed with a confidence score and recommended actions for the user.

## Installation

To set up the project, follow these steps:

1. Open a terminal in the project folder.
2. Ensure Python 3.11 or 3.13 is installed and available on the PATH.
3. Install dependencies using the `requirements.txt` file.

```powershell
cd "C:\Users\hansa\OneDrive\Desktop\KRUSHA\PROJECT\2- Final Krusha-Nasit FYP\0410138-phishing-detection\phishing-detection-app"
python -m pip install -r requirements.txt
```

If you prefer a virtual environment, create and activate it first:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the App

Once dependencies are installed, run the Streamlit application:

```powershell
python -m streamlit run app.py
```

After starting the server, open the local URL shown in the terminal, typically:

- `http://localhost:8501`

## Usage

The app provides several sections in the sidebar:

- **Dashboard**: Overview of the project workflow and a quick prediction demo.
- **Email Prediction**: Paste or select example email content and run phishing analysis.
- **Model Results**: View evaluation data, charts, and saved performance metrics.
- **Methodology**: Read about the dataset, preprocessing, feature extraction, model training, and prototype development.
- **About Project**: Learn the project aim, objectives, features, and ethical notes.

The email prediction page can show whether a message is classified as phishing or legitimate, and includes confidence scoring plus cleaned text details.

## Model and Data Files

The app depends on the saved model and feature extraction files in the same directory as `app.py`:

- `phishing_model.pkl`
- `tfidf_vectorizer.pkl`
- `model_metadata.pkl` (optional)

If these files are missing, the application displays a warning and does not attempt predictions.

## Project Methodology

The prototype is based on an applied machine learning pipeline:

- **Data collection**: A public phishing dataset is used to avoid privacy concerns and to support reproducible evaluation.
- **Preprocessing**: Email text is cleaned using a standardized sequence of transformations for consistent input representation.
- **Feature extraction**: TF-IDF vectorization converts cleaned text into a numerical feature matrix.
- **Model training**: Multiple supervised learning models are tested and compared on the same feature set.
- **Evaluation**: Performance is assessed using metrics such as accuracy, precision, recall, and F1-score, supported by visual aids like confusion matrix and ROC curves.
- **Prototype integration**: The final selected model and vectorizer are integrated into a Streamlit application for live demonstration.

## Design and Interface

The app is designed with an engaging visual style and user-friendly layout. Custom CSS is injected through Streamlit markdown to create:

- A polished background gradient and theme
- Sidebar navigation with colored styling
- Glass-style cards for workflow, metrics, and results
- Clear result boxes for phishing and legitimate outcomes
- Buttons and input area styling for modern presentation

This design enhances the demonstration quality of the MSc project while maintaining functional clarity.

## Dependencies

The primary Python dependencies include:

- `streamlit`
- `pandas`
- `numpy`
- `scikit-learn`
- `joblib`
- `matplotlib`

These packages are required to run the web application, load saved model files, perform prediction logic, and display results.

## Notes

- The prototype is intended for academic demonstration and decision support only.
- Prediction results are based on the trained model and should not replace professional security tools.
- The model is best used as part of a broader security process, including human review of suspicious messages.
- The project does not collect user email data and relies on local evaluation files.

## File Structure

```
0410138-phishing-detection/
├── phishing-detection-app/
│   ├── app.py
│   ├── requirements.txt
│   ├── phishing_model.pkl
│   ├── tfidf_vectorizer.pkl
│   ├── model_metadata.pkl
│   ├── model_performance_results.csv
│   ├── figure_1_class_distribution.png
│   ├── figure_2_model_performance_comparison.png
│   ├── figure_3_confusion_matrix.png
│   └── figure_4_roc_curve.png
├── VS Code Command to RUN THE PROJECT.txt
├── krusha-project-fyp-uk.ipynb
├── Final R2D Krusha FYP Report .docx
└── kru-*.png
```

## Final Remarks

PhishGuard provides a polished and functional demonstration of phishing email detection using machine learning and an interactive web interface. It is an effective project artefact for MSc presentation, highlighting data preprocessing, feature engineering, model evaluation, and real-time prototype deployment using Streamlit.

For best results, ensure all required serialized model files are present in the `phishing-detection-app` folder before launching the application.
