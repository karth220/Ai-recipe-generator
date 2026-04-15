from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key="AIzaSyC6weABRz9pXkAmIUkvugSrmhqr2kSSthw")
model = genai.GenerativeModel('gemini-flash-latest')


@app.route('/')
def home():
    """Renders the main dashboard."""
    return render_template('index.html')

@app.route('/get_recipe', methods=['POST'])
def get_recipe():
    """Generates the recipe, calories, and health score."""
    try:
        data = request.json
        ingredients = data.get('ingredients', '')
        meal_type = data.get('mealType', 'Dinner')

        if not ingredients:
            return jsonify({"error": "Ingredients list is empty"}), 400

        prompt = f"""
        Create a professional {meal_type} recipe using these ingredients: {ingredients}.
        
        REQUIRED FORMAT:
        1. Start with the Recipe Title.
        2. Provide exactly: 'Calories: [estimated number]'
        3. Provide exactly: 'Health Score: [1-10]/10'
        4. List Prep Time and Cook Time.
        5. Provide numbered cooking instructions.
        
        Include a small footer note: "Made in SRM."
        """

        response = model.generate_content(prompt)
        recipe_text = response.text

        return jsonify({"recipe": recipe_text})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": "Failed to connect to AI model. Check your API key."}), 500

@app.route('/generate_image', methods=['POST'])
def generate_image():
    """
    Returns a food-related image URL.
    Note: For production, integrate a DALL-E or Stable Diffusion API here.
    """
    data = request.json
    dish_name = data.get('dishName', 'food')
    
    # Using a high-quality static placeholder that mimics a professional food photo
    # You can update this to a dynamic API like Unsplash or a dedicated AI Image API
    image_url = "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&q=80&w=1000"
    
    return jsonify({"image_url": image_url})

# ---------------------------------------------------------
# 3. RUN THE SERVER
# ---------------------------------------------------------

if __name__ == '__main__':
    # Running on port 5000 by default
    app.run(debug=True, port=5000)