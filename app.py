from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os
import matplotlib.pyplot as plt

app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')


 
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
 
        if email == "Lebz@edu" and password == "1234":
            return "Login Successful!"
        else:
            return "Invalid "

    return render_template('loginpage.html')


 
@app.route('/register', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

         
        return f"User {username} registered successfully!"

    return render_template('register.html')

@app.route('/data')
def data():
    url="Apple_data.csv"
    data=pd.read_csv(url)
    data= data.dropna()
    data = data.drop(index=0)



 #data.rename(columns={"old_name": "new_name"})
 


    
    table = data.to_html(classes='table table-striped', index=False)

  
    return render_template('data.html', table=table)
@app.route('/graph')

def graph():
    url = "Apple_data.csv"
    data = pd.read_csv(url)

    data = data.dropna()
    data = data.drop(index=0)
    kwh = ["Year1_kWh","Year2_kWh", "Year3_kWh", "Year4_kWh", "Year5_kWh"]
    co2 = ["Year1_CO2e","Year2_CO2e", "Year3_CO2e", "Year4_CO2e", "Year5_CO2e"]
    x=data[kwh].values.flatten()
    y=data[co2].values.flatten()

  


  
    plt.title("Apple Data Graph")
    plt.xlabel("KWh values")
    plt.ylabel("CO2 values")
    plt.scatter(x,y)
    

    
    path = os.path.join(app.root_path, "static", "graph.png")
    plt.savefig(path)
    plt.close()

    return render_template("graph.html")
@app.route('/graph2')

def graph2():
    url = "Apple_data.csv"
    data = pd.read_csv(url)

    data = data.dropna()
    data = data.drop(index=0)
    
    
    x1=["Year1_kWh"]
    x2=["Year2_kWh"]
    x3=["Year3_kWh"]
    x4=["Year4_kWh"]
    x5=["Year5_kWh"]
    plt.title("Electricity Graph")
    plt.xlabel("electricity")
    
    

    plt.bar(x1,x2,x3,x4)

    path = os.path.join(app.root_path, "static", "graph.png")
    plt.savefig(path)
    plt.close()

    return render_template("graph2.html")




 
@app.route('/datasum')
def summary():
    data = pd.read_csv("Apple_data.csv")

    data = data.dropna()
    data = data.drop(index=0)
    

     
    kwh = ["Year1_kWh", "Year2_kWh", "Year3_kWh", "Year4_kWh", "Year5_kWh"]
    totalkwh = data[kwh].sum().sum()


    co2 = ["Year1_CO2e", "Year2_CO2e", "Year3_CO2e", "Year4_CO2e", "Year5_CO2e"]
    totalco2 = data[co2].sum().sum()
    

    return render_template(
        "sumpage.html",
        total_kwh=totalkwh,
        total_co2=totalco2
    )


    



if __name__ == "__main__":
    app.run(debug=True)
