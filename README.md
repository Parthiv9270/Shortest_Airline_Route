# ✈️ Shortest Airline Route

This project helps users find the **shortest flight route between two airports** using **Dijkstra’s Algorithm**.  
It also visualizes the path on a **world map** with great-circle routes.  

---

## 📂 Project Structure  
- **`Route.py`** → Main Flask application that handles route calculation and visualization.  
- **`Full_Merge_of_All_Unique Airports.csv`** → Dataset containing airport information (ID, name, latitude, longitude, etc.).  
- **`Updated_Airline_Routes.csv`** → Dataset containing airline routes with departure, destination, and distance.  
- **`templates/index.html`** → Web interface for user input (source & destination airports).  

---

## ⚙️ Features  
✅ Input **source** and **destination** airports via web form  
✅ Uses **Dijkstra’s Algorithm** to compute the shortest path  
✅ Handles missing/invalid airports gracefully  
✅ Displays the **total distance** of the route  
✅ Plots the route on a **world map** using `Basemap` & `Matplotlib`  

---

## 🚀 Installation & Setup  

### 1. Clone Repository  
```bash
git clone https://github.com/your-username/airline-route-finder.git
cd airline-route-finder
```

### 2. Install Dependencies  
Make sure you have **Python 3.8+** installed, then run:  
```bash
pip install flask pandas matplotlib basemap
```

> ⚠️ Note: Installing `basemap` may require extra steps depending on your OS.  

### 3. Run the Application  
```bash
python Route.py
```

The app will start on:  
👉 [http://127.0.0.1:5000/](http://127.0.0.1:5000/)  

---

## 🌍 Usage  
1. Open the web app in your browser  
2. Enter **source airport** and **destination airport**  
3. Click **Submit**  
4. The system will:  
   - Show the **shortest path**  
   - Display **total distance (KM)**  
   - Plot the route on a **world map**  

---

## 🛠️ Tech Stack  
- **Backend:** Flask (Python)  
- **Algorithm:** Dijkstra’s Shortest Path  
- **Visualization:** Basemap, Matplotlib  
- **Data Handling:** Pandas  
- **Frontend:** HTML (Jinja templates)  

---

## 📊 Example Output  
- **Shortest Route:** *Delhi Airport → Dubai Airport → London Airport*  
- **Distance:** `6,780 KM`  
- **World Map:** Displays plotted route  

---

## 🤝 Contributing  
Pull requests are welcome! For major changes, please open an issue first to discuss.  

---

## 📄 License  
This project is licensed under the **MIT License** – free to use & modify.  
