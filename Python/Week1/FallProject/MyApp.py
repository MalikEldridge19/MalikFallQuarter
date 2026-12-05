# import the Flask library into this file
from flask import Flask, render_template

# create a new Flask app named "app"
app = Flask(__name__)

# create a homepage for our Flask app (website)
@app.route('/') # The route to the home page
def Index(): # This function will be called when the user visits the home page
    return render_template('Index.html') # Load the Index.html template

@app.route('/ethical')
def Ethical():
    for pillar in triviaQuestions:
        if pillar["question"] == "Why must Coca-Cola follow food and beverage safety regulations?":
            return render_template("ethical.html")

@app.route('/legal')
def Legal():
    return render_template("legal.html")

@app.route('/economic')
def Economic():
    return render_template("economic.html")

@app.route('/philanthropy')
def Philanthropy():
    return render_template("philanthropy.html")


if __name__ == '__main__':
    app.run(debug = True)
# APP DATA
triviaQuestions = [
    {
        "question": "Why must Coca-Cola follow food and beverage safety regulations?",
        "answer": "To protect consumers and ensure products are safe",
        "explanation": "Coca-Cola must follow food safety regulations to make sure its beverages are safe for people to consume. These rules help prevent contamination and protect customers from health risks."
    },
    {
        "question": "Why is reducing plastic waste an important ethical responsibility?",
        "answer": "It helps protect the environment",
        "explanation": "Plastic pollution can harm wildlife, oceans, and communities. By improving packaging, recycling, and reducing waste, Coca-Cola can help limit its environmental impact."
    },
    {
        "question": "Which of these is an example of Coca-Cola's philanthropic efforts?",
        "answer": "Supporting community development projects",
        "explanation": "Coca-Cola supports community projects through charitable donations and its foundation. These efforts can help improve education, provide resources, and create better opportunities for people."
    },
    {
        "question": "Why is it important for Coca=Cola to invest in sustainable business practices?",
        "answer": "To support long-term business success while benefiting society and the environment",
        "explanation": "Sustainable business practices help Coca-Cola reduce waste, manage resources, and prepare for future challenges. This can benefit the environment while helping the company remain successful over time."
    },
    {
        "question": "What is one way Coca-Cola has supported communities?",
        "answer": "Through educational and community programs",
        "explanation": "Coca-Cola has supported programs that provide educational opportunities and help communities develop. These programs demonstrate how businesses can use their resources to make a positive difference."
    }
]