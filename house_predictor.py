from flask import Flask, render_template_string, request, jsonify
import numpy as np

app = Flask(__name__)

# Hardcoded model coefficients (trained on hypothetical data)
# These coefficients simulate a trained linear regression model
INTERCEPT = 50000  # Base price
WEIGHT_SQFT = 150  # Price increase per square foot
WEIGHT_BEDROOMS = 25000  # Price increase per bedroom
WEIGHT_AGE = -2000  # Price decrease per year of age

def predict_price(sqft, bedrooms, age):
    """
    Multiple Linear Regression Formula:
    Price = Intercept + (SqFt * Weight_SqFt) + (Bedrooms * Weight_Beds) + (Age * Weight_Age)
    """
    price = INTERCEPT + (sqft * WEIGHT_SQFT) + (bedrooms * WEIGHT_BEDROOMS) + (age * WEIGHT_AGE)
    return max(0, price)  # Ensure non-negative price

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>House Price Predictor - ML Regression</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .fade-in {
            animation: fadeIn 0.5s ease-out;
        }
        .gradient-bg {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
    </style>
</head>
<body class="bg-gray-50 min-h-screen py-12 px-4">
    <div class="max-w-2xl mx-auto">
        <!-- Header -->
        <div class="text-center mb-12 fade-in">
            <h1 class="text-5xl font-bold text-gray-800 mb-4">🏡 House Price Predictor</h1>
            <p class="text-lg text-gray-600">Multiple Linear Regression Model</p>
            <div class="mt-4 inline-block bg-purple-100 text-purple-800 px-4 py-2 rounded-full text-sm font-semibold">
                ML-Powered Estimation
            </div>
        </div>

        <!-- Main Card -->
        <div class="bg-white rounded-2xl shadow-2xl p-8 fade-in">
            <!-- Model Formula Display -->
            <div class="mb-8 p-4 bg-gradient-to-r from-purple-50 to-indigo-50 rounded-lg border border-purple-200">
                <h3 class="text-sm font-semibold text-purple-900 mb-2">📊 Regression Formula:</h3>
                <p class="text-xs text-purple-800 font-mono">
                    Price = ₹50,000 + (SqFt × ₹150) + (Bedrooms × ₹25,000) + (Age × -₹2,000)
                </p>
            </div>

            <!-- Input Form -->
            <form id="predictionForm" class="space-y-6">
                <!-- Square Footage -->
                <div>
                    <label class="block text-sm font-semibold text-gray-700 mb-2">
                        Square Footage
                    </label>
                    <input 
                        type="number" 
                        id="sqft" 
                        name="sqft" 
                        required 
                        min="500" 
                        max="10000"
                        value="2000"
                        class="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-purple-500 focus:ring-2 focus:ring-purple-200 transition-all outline-none text-lg"
                        placeholder="e.g., 2000"
                    >
                    <p class="mt-1 text-xs text-gray-500">Typical range: 500 - 10,000 sq ft</p>
                </div>

                <!-- Number of Bedrooms -->
                <div>
                    <label class="block text-sm font-semibold text-gray-700 mb-2">
                        Number of Bedrooms
                    </label>
                    <input 
                        type="number" 
                        id="bedrooms" 
                        name="bedrooms" 
                        required 
                        min="1" 
                        max="10"
                        value="3"
                        class="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-purple-500 focus:ring-2 focus:ring-purple-200 transition-all outline-none text-lg"
                        placeholder="e.g., 3"
                    >
                    <p class="mt-1 text-xs text-gray-500">Typical range: 1 - 10 bedrooms</p>
                </div>

                <!-- Age of House -->
                <div>
                    <label class="block text-sm font-semibold text-gray-700 mb-2">
                        Age of House (years)
                    </label>
                    <input 
                        type="number" 
                        id="age" 
                        name="age" 
                        required 
                        min="0" 
                        max="200"
                        value="10"
                        class="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-purple-500 focus:ring-2 focus:ring-purple-200 transition-all outline-none text-lg"
                        placeholder="e.g., 10"
                    >
                    <p class="mt-1 text-xs text-gray-500">0 = brand new, higher = older</p>
                </div>

                <!-- Submit Button -->
                <button 
                    type="submit" 
                    class="w-full gradient-bg text-white font-bold py-4 px-6 rounded-lg hover:opacity-90 transform hover:scale-105 transition-all duration-200 shadow-lg text-lg"
                >
                    🔮 Predict House Price
                </button>
            </form>

            <!-- Result Display -->
            <div id="result" class="mt-8 hidden">
                <div class="bg-gradient-to-r from-green-50 to-emerald-50 border-2 border-green-300 rounded-xl p-6 text-center fade-in">
                    <p class="text-sm font-semibold text-green-700 mb-2">PREDICTED PRICE</p>
                    <p id="predictedPrice" class="text-5xl font-bold text-green-700 mb-2"></p>
                    <p class="text-sm text-green-600">Based on Linear Regression Model</p>
                </div>

                <!-- Feature Contributions -->
                <div id="breakdown" class="mt-6 p-4 bg-gray-50 rounded-lg">
                    <h4 class="text-sm font-semibold text-gray-700 mb-3">Price Breakdown:</h4>
                    <div class="space-y-2 text-sm text-gray-600"></div>
                </div>
            </div>

            <!-- Loading State -->
            <div id="loading" class="mt-8 hidden text-center">
                <div class="inline-block animate-spin rounded-full h-10 w-10 border-4 border-purple-500 border-t-transparent"></div>
                <p class="mt-2 text-gray-600">Calculating prediction...</p>
            </div>
        </div>

        <!-- Model Info -->
        <div class="mt-8 text-center text-sm text-gray-500">
            <p>This model uses Multiple Linear Regression with hardcoded coefficients.</p>
            <p class="mt-1">Real-world models would be trained on actual market data.</p>
        </div>
    </div>

    <script>
        document.getElementById('predictionForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const sqft = parseFloat(document.getElementById('sqft').value);
            const bedrooms = parseFloat(document.getElementById('bedrooms').value);
            const age = parseFloat(document.getElementById('age').value);
            
            // Show loading
            document.getElementById('loading').classList.remove('hidden');
            document.getElementById('result').classList.add('hidden');
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ sqft, bedrooms, age })
                });
                
                const data = await response.json();
                
                // Hide loading
                document.getElementById('loading').classList.add('hidden');
                
                // Display result
                const resultDiv = document.getElementById('result');
                const priceElement = document.getElementById('predictedPrice');
                priceElement.textContent = '₹' + data.price.toLocaleString('en-US', {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2
                });
                
                // Display breakdown
                const breakdownDiv = document.querySelector('#breakdown .space-y-2');
                breakdownDiv.innerHTML = `
                    <div class="flex justify-between">
                        <span>Base Price (Intercept):</span>
                        <span class="font-semibold">₹₹{data.breakdown.intercept.toLocaleString()}</span>
                    </div>
                    <div class="flex justify-between">
                        <span>Square Footage (₹{sqft} × ₹150):</span>
                        <span class="font-semibold text-green-600">+₹₹{data.breakdown.sqft.toLocaleString()}</span>
                    </div>
                    <div class="flex justify-between">
                        <span>Bedrooms (₹{bedrooms} × ₹25,000):</span>
                        <span class="font-semibold text-green-600">+₹₹{data.breakdown.bedrooms.toLocaleString()}</span>
                    </div>
                    <div class="flex justify-between">
                        <span>Age (₹{age} × -₹2,000):</span>
                        <span class="font-semibold text-red-600">₹{data.breakdown.age >= 0 ? '+' : ''}₹₹{data.breakdown.age.toLocaleString()}</span>
                    </div>
                    <div class="flex justify-between pt-2 border-t-2 border-gray-300 font-bold">
                        <span>Total:</span>
                        <span class="text-green-700">₹₹{data.price.toLocaleString('en-US', {minimumFractionDigits: 2})}</span>
                    </div>
                `;
                
                resultDiv.classList.remove('hidden');
            } catch (error) {
                document.getElementById('loading').classList.add('hidden');
                alert('Error calculating prediction. Please try again.');
                console.error(error);
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        sqft = float(data['sqft'])
        bedrooms = float(data['bedrooms'])
        age = float(data['age'])
        
        # Calculate prediction
        predicted_price = predict_price(sqft, bedrooms, age)
        
        # Calculate breakdown for transparency
        breakdown = {
            'intercept': INTERCEPT,
            'sqft': sqft * WEIGHT_SQFT,
            'bedrooms': bedrooms * WEIGHT_BEDROOMS,
            'age': age * WEIGHT_AGE
        }
        
        return jsonify({
            'price': round(predicted_price, 2),
            'breakdown': breakdown
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)