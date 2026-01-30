# 🌸 Iris Flower Classification

A machine learning web application that predicts Iris flower species using a Logistic Regression model. Built with Streamlit for an interactive user experience.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.53.1-FF4B4B)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-F7931E)
![License](https://img.shields.io/badge/license-MIT-green)

## 🎯 Overview

This project demonstrates a complete machine learning pipeline from data exploration to deployment. It classifies Iris flowers into three species (Setosa, Versicolor, and Virginica) based on four key measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The trained model is deployed as an interactive web application using Streamlit, allowing users to input flower measurements and receive instant predictions.

## ✨ Features

- 🔮 **Real-time Predictions**: Interactive web interface for instant species classification
- 📊 **Exploratory Data Analysis**: Comprehensive EDA with visualizations in Jupyter notebook
- 🎯 **High Accuracy**: Logistic Regression model with StandardScaler preprocessing
- 💾 **Persistent Models**: Pre-trained model and scaler saved as pickle files
- 🎨 **User-Friendly UI**: Clean and intuitive Streamlit interface
- 📈 **Visualization**: Distribution plots and scatter plots for data insights

## 📊 Dataset

The project uses the classic **Iris Dataset**, one of the most famous datasets in machine learning:

- **Total Samples**: 150
- **Features**: 4 numerical features
- **Classes**: 3 species (Setosa, Versicolor, Virginica)
- **File**: `iris.csv`

## 🧠 Model Architecture

**Algorithm**: Logistic Regression (Multi-class Classification)

**Pipeline**:

1. **Data Preprocessing**:
   - Train-test split (80-20 ratio)
   - Feature scaling using StandardScaler
2. **Model Training**:
   - Logistic Regression with default parameters
   - Fit on scaled training data
3. **Prediction**:
   - Input features → StandardScaler → Model → Species prediction

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**:

   ```bash
   git clone https://github.com/Pratham-Prog861/iris-classification-streamlit.git
   cd iris-classification-streamlit
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - Windows:

     ```bash
     .venv\Scripts\activate
     ```

   - macOS/Linux:

     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Training the Model

1. Open and run the Jupyter notebook:

   ```bash
   jupyter notebook code.ipynb
   ```

2. Execute all cells to:
   - Load and explore the dataset
   - Perform exploratory data analysis
   - Train the Logistic Regression model
   - Save the trained model and scaler as `.pkl` files

### Running the Web Application

1. **Start the Streamlit app**:

   ```bash
   streamlit run app.py
   ```

2. **Access the application**:
   - Open your browser and navigate to `http://localhost:8501`

3. **Make Predictions**:
   - Adjust the sliders to input flower measurements
   - Click the "Predict" button
   - View the predicted species instantly

### Example Usage

```python
# Input values (in cm):
Sepal Length: 5.1
Sepal Width: 3.5
Petal Length: 1.4
Petal Width: 0.2

# Output:
Predicted class: Setosa
```

## 📁 Project Structure

```bash
ai-ml-prac/
│
├── app.py                 # Streamlit web application
├── code.ipynb            # Jupyter notebook for model training & EDA
├── iris.csv              # Dataset
├── requirements.txt      # Python dependencies
├── Readme.md            # Project documentation
├── model.pkl            # Trained Logistic Regression model
├── scaler.pkl           # Fitted StandardScaler
└── .venv/               # Virtual environment (not tracked)
```

## 🖼️ Screenshots

### Web Application Interface

_Interactive input controls for flower measurements_

### Prediction Results

_Real-time species classification results_

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Streamlit**: Web application framework
- **scikit-learn**: Machine learning library
- **pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **matplotlib & seaborn**: Data visualization
- **pickle**: Model serialization

## 📈 Model Performance

The model achieves excellent performance on the Iris dataset:

- **Algorithm**: Logistic Regression
- **Preprocessing**: StandardScaler normalization
- **Training Split**: 80% training, 20% testing
- **Random State**: 42 (for reproducibility)

## 🔮 Future Enhancements

- [ ] Add model performance metrics (accuracy, confusion matrix)
- [ ] Implement additional ML algorithms (SVM, Random Forest, Neural Networks)
- [ ] Add model comparison dashboard
- [ ] Include confidence scores in predictions
- [ ] Deploy to cloud platform (Streamlit Cloud, Heroku, AWS)
- [ ] Add data upload functionality for batch predictions
- [ ] Create API endpoint for programmatic access
- [ ] Implement A/B testing for model versions

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👤 Author

**Pratham**

- GitHub: [@pratham-prog861](https://github.com/pratham-prog861)

## 🙏 Acknowledgments

- UCI Machine Learning Repository for the Iris Dataset
- Streamlit team for the amazing framework
- scikit-learn contributors for the ML tools

---

⭐ **Star this repository if you find it helpful!**

Made with ❤️ by Pratham
