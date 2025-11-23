# 🏡 House Price Predictor - Multiple Linear Regression

A Flask web application that predicts house prices using a Multiple Linear Regression model. This project demonstrates fundamental ML concepts with a sleek, modern user interface.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Overview

This application implements a Multiple Linear Regression model to predict house prices based on three key features:
- **Square Footage** - Size of the house
- **Number of Bedrooms** - Count of bedrooms
- **Age of House** - Years since construction

The model uses hardcoded coefficients that simulate a trained regression model, making it perfect for educational purposes and demonstrations.

## 🎯 Features

- ✨ **Modern UI** - Clean, responsive design with Tailwind CSS
- 📊 **Real-time Predictions** - Instant price calculations
- 🔍 **Transparent Breakdown** - See how each feature contributes to the final price
- 📱 **Mobile Responsive** - Works seamlessly on all devices
- 🎨 **Beautiful Animations** - Smooth transitions and loading states
- 📈 **Formula Display** - View the regression equation in real-time

## 🧮 Regression Model

The prediction uses the following Multiple Linear Regression formula:

```
Price = Intercept + (SqFt × Weight_SqFt) + (Bedrooms × Weight_Beds) + (Age × Weight_Age)
```

### Model Coefficients:
- **Intercept**: $50,000 (base price)
- **Weight_SqFt**: $150 per square foot
- **Weight_Bedrooms**: $25,000 per bedroom
- **Weight_Age**: -$2,000 per year (depreciation)

### Example Calculation:
For a house with:
- 2,000 sq ft
- 3 bedrooms
- 10 years old

```
Price = $50,000 + (2,000 × $150) + (3 × $25,000) + (10 × -$2,000)
Price = $50,000 + $300,000 + $75,000 - $20,000
Price = $405,000
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/house-price-predictor.git
   cd house-price-predictor
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python house_predictor.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
house-price-predictor/
│
├── house_predictor.py      # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
└── .gitignore            # Git ignore file
```

## 🎮 Usage

1. **Enter House Details**
   - Square Footage (500 - 10,000 sq ft)
   - Number of Bedrooms (1 - 10)
   - Age of House (0 - 200 years)

2. **Click "Predict House Price"**
   - The model calculates the predicted price instantly

3. **View Results**
   - See the predicted price in large, prominent display
   - Review the detailed breakdown showing each feature's contribution

## 🔧 Customization

### Modifying Model Coefficients

To adjust the model's behavior, edit the coefficients in `house_predictor.py`:

```python
INTERCEPT = 50000           # Base price
WEIGHT_SQFT = 150          # Price per square foot
WEIGHT_BEDROOMS = 25000    # Price per bedroom
WEIGHT_AGE = -2000         # Price change per year
```

### Changing Input Ranges

Modify the HTML form validation in the template:

```python
min="500" max="10000"  # Square footage range
min="1" max="10"       # Bedrooms range
min="0" max="200"      # Age range
```

## 🌐 API Endpoints

### `GET /`
Returns the main HTML interface

### `POST /predict`
Predicts house price based on input features

**Request Body:**
```json
{
  "sqft": 2000,
  "bedrooms": 3,
  "age": 10
}
```

**Response:**
```json
{
  "price": 405000.00,
  "breakdown": {
    "intercept": 50000,
    "sqft": 300000,
    "bedrooms": 75000,
    "age": -20000
  }
}
```

## 📚 Technical Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, Tailwind CSS
- **Computation**: NumPy
- **JavaScript**: Vanilla JS for async requests

## 🎓 Educational Value

This project is ideal for:
- Learning Multiple Linear Regression concepts
- Understanding Flask web development
- Exploring ML model deployment
- Practicing full-stack development

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

## 📝 Future Enhancements

- [ ] Train model on real housing data
- [ ] Add more features (location, amenities, etc.)
- [ ] Implement data visualization with charts
- [ ] Add model accuracy metrics
- [ ] Create API documentation with Swagger
- [ ] Add user authentication for saving predictions
- [ ] Implement comparison with actual market prices

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author


Project Link: [[https://github.com/yourusername/house-price-predictor](https://github.com/for-real-afk/house_prediction_app.git)

## 🙏 Acknowledgments

- Flask documentation for excellent guides
- Tailwind CSS for the utility-first CSS framework
- The open-source community for inspiration

## 📞 Support

If you have any questions or run into issues, please:
- Open an issue on GitHub
- Contact me at your.email@example.com

---

⭐ If you found this project helpful, please give it a star on GitHub!