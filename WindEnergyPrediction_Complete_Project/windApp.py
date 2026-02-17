from flask import Flask, render_template, request
import pickle
import numpy as np
import requests

app = Flask(__name__)
model = pickle.load(open("model.sav", "rb"))

API_KEY = "YOUR_OPENWEATHER_API_KEY"

@app.route('/')
def home():
    return render_template("index.html",
                           temperature="",
                           humidity="",
                           pressure="",
                           wind_speed="",
                           prediction_text="")

@app.route('/windapi', methods=['POST'])
def weather():
    city = request.form.get('city', '').strip().lower()
    
    # Comprehensive Indian Weather Database: States, Districts, Cities, Towns, Villages & Mandals
    mock_data = {
        # ============= ANDHRA PRADESH =============
        'andhra pradesh': {'temp': 27.3, 'humidity': 62, 'pressure': 1011, 'wind_speed': 4.3},
        # Hyderabad District & Mandals
        'hyderabad': {'temp': 27.2, 'humidity': 60, 'pressure': 1012, 'wind_speed': 4.2},
        'hyderabad mandal': {'temp': 27.2, 'humidity': 60, 'pressure': 1012, 'wind_speed': 4.2},
        'kukatpally': {'temp': 27.2, 'humidity': 60, 'pressure': 1012, 'wind_speed': 4.2},
        'serilingampalli': {'temp': 27.4, 'humidity': 61, 'pressure': 1012, 'wind_speed': 4.1},
        'tandur': {'temp': 27.5, 'humidity': 62, 'pressure': 1011, 'wind_speed': 4.2},
        'shamshabad': {'temp': 27.3, 'humidity': 61, 'pressure': 1011, 'wind_speed': 4.2},
        'ranga reddy': {'temp': 27.3, 'humidity': 61, 'pressure': 1011, 'wind_speed': 4.2},
        'secunderabad': {'temp': 27.1, 'humidity': 61, 'pressure': 1012, 'wind_speed': 4.2},
        'ameerpet': {'temp': 27.2, 'humidity': 60, 'pressure': 1012, 'wind_speed': 4.2},
        
        # Visakhapatnam District & Mandals
        'visakhapatnam': {'temp': 28.1, 'humidity': 65, 'pressure': 1012, 'wind_speed': 4.8},
        'visakhapatnam mandal': {'temp': 28.1, 'humidity': 65, 'pressure': 1012, 'wind_speed': 4.8},
        'gajuwaka': {'temp': 28.2, 'humidity': 66, 'pressure': 1012, 'wind_speed': 4.8},
        'chodavaram': {'temp': 28.0, 'humidity': 64, 'pressure': 1012, 'wind_speed': 4.7},
        'araku': {'temp': 27.5, 'humidity': 68, 'pressure': 1012, 'wind_speed': 4.5},
        'bhimili': {'temp': 28.3, 'humidity': 66, 'pressure': 1012, 'wind_speed': 4.9},
        
        # Vijayawada District & Mandals
        'vijayawada': {'temp': 28.5, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        'vijayawada mandal': {'temp': 28.5, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        'ibrahimpatnam': {'temp': 28.4, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.6},
        'gannavaram': {'temp': 28.6, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.5},
        'nuzvid': {'temp': 28.4, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.6},
        
        # Tirupati District & Mandals
        'tirupati': {'temp': 27.8, 'humidity': 61, 'pressure': 1011, 'wind_speed': 4.1},
        'tirupati mandal': {'temp': 27.8, 'humidity': 61, 'pressure': 1011, 'wind_speed': 4.1},
        'chandragiri': {'temp': 27.9, 'humidity': 62, 'pressure': 1011, 'wind_speed': 4.0},
        'satyavedu': {'temp': 27.7, 'humidity': 60, 'pressure': 1011, 'wind_speed': 4.2},
        'srikalahasti': {'temp': 27.6, 'humidity': 60, 'pressure': 1011, 'wind_speed': 4.1},
        
        # Nellore District & Mandals
        'nellore': {'temp': 28.3, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.4},
        'nellore mandal': {'temp': 28.3, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.4},
        'sulurpet': {'temp': 28.4, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.4},
        'kaviti': {'temp': 28.2, 'humidity': 67, 'pressure': 1011, 'wind_speed': 4.3},
        'gudur': {'temp': 28.5, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.3},
        
        # ============= KARNATAKA =============
        'karnataka': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        # Bangalore District & Mandals
        'bangalore': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'bangalore mandal': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'whitefield': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'indiranagar': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'hebbal': {'temp': 25.1, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'hosakote mandal': {'temp': 25.2, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.4},
        'hosakote': {'temp': 25.2, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.4},
        'devanahalli': {'temp': 25.0, 'humidity': 55, 'pressure': 1013, 'wind_speed': 4.5},
        'chikkaballapur mandal': {'temp': 25.0, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.4},
        'channapatna mandal': {'temp': 25.3, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.4},
        
        # Mysore District & Mandals
        'mysore': {'temp': 24.8, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.3},
        'mysore mandal': {'temp': 24.8, 'humidity': 56, 'pressure': 1013, 'wind_speed': 4.3},
        'nanjanagud mandal': {'temp': 24.6, 'humidity': 57, 'pressure': 1013, 'wind_speed': 4.2},
        'hunsur mandal': {'temp': 24.7, 'humidity': 57, 'pressure': 1013, 'wind_speed': 4.1},
        'periyapatna': {'temp': 24.5, 'humidity': 58, 'pressure': 1013, 'wind_speed': 4.0},
        
        # Mangalore District & Mandals
        'mangalore': {'temp': 26.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'mangalore mandal': {'temp': 26.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'bantwal mandal': {'temp': 27.0, 'humidity': 70, 'pressure': 1013, 'wind_speed': 5.0},
        'puttur mandal': {'temp': 26.8, 'humidity': 69, 'pressure': 1013, 'wind_speed': 5.0},
        'ujire': {'temp': 26.7, 'humidity': 69, 'pressure': 1013, 'wind_speed': 5.0},
        
        # ============= MAHARASHTRA =============
        'maharashtra': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        # Mumbai District & Mandals
        'mumbai': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        'mumbai mandal': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        'south mumbai': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        'andheri': {'temp': 28.6, 'humidity': 66, 'pressure': 1012, 'wind_speed': 5.1},
        'bandra': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        'mulund': {'temp': 28.4, 'humidity': 64, 'pressure': 1012, 'wind_speed': 5.2},
        'powai': {'temp': 28.4, 'humidity': 64, 'pressure': 1012, 'wind_speed': 5.2},
        'dadar': {'temp': 28.5, 'humidity': 65, 'pressure': 1012, 'wind_speed': 5.2},
        
        # Thane District & Mandals
        'thane': {'temp': 28.6, 'humidity': 66, 'pressure': 1012, 'wind_speed': 5.1},
        'thane mandal': {'temp': 28.6, 'humidity': 66, 'pressure': 1012, 'wind_speed': 5.1},
        'kalyan mandal': {'temp': 28.7, 'humidity': 67, 'pressure': 1012, 'wind_speed': 5.0},
        'dombivali mandal': {'temp': 28.7, 'humidity': 67, 'pressure': 1012, 'wind_speed': 5.0},
        'ulhasnagar': {'temp': 28.8, 'humidity': 67, 'pressure': 1012, 'wind_speed': 4.9},
        
        # Pune District & Mandals
        'pune': {'temp': 26.8, 'humidity': 58, 'pressure': 1012, 'wind_speed': 4.8},
        'pune mandal': {'temp': 26.8, 'humidity': 58, 'pressure': 1012, 'wind_speed': 4.8},
        'pimpri mandal': {'temp': 26.9, 'humidity': 59, 'pressure': 1012, 'wind_speed': 4.7},
        'chinchwad mandal': {'temp': 27.0, 'humidity': 59, 'pressure': 1012, 'wind_speed': 4.7},
        'hadapsar': {'temp': 26.7, 'humidity': 57, 'pressure': 1012, 'wind_speed': 4.8},
        'kothrud': {'temp': 26.7, 'humidity': 57, 'pressure': 1012, 'wind_speed': 4.8},
        
        # ============= TAMIL NADU =============
        'tamil nadu': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        # Chennai District & Mandals
        'chennai': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'chennai mandal': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'mylapore': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'anna nagar': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'kodambakkam': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        't nagar': {'temp': 28.9, 'humidity': 68, 'pressure': 1013, 'wind_speed': 5.1},
        'velachery': {'temp': 28.8, 'humidity': 67, 'pressure': 1013, 'wind_speed': 5.1},
        'tambaram mandal': {'temp': 28.7, 'humidity': 67, 'pressure': 1013, 'wind_speed': 5.2},
        'chengalpattu mandal': {'temp': 28.6, 'humidity': 66, 'pressure': 1013, 'wind_speed': 5.2},
        
        # Coimbatore District & Mandals
        'coimbatore': {'temp': 27.8, 'humidity': 62, 'pressure': 1013, 'wind_speed': 4.7},
        'coimbatore mandal': {'temp': 27.8, 'humidity': 62, 'pressure': 1013, 'wind_speed': 4.7},
        'avinashi mandal': {'temp': 27.6, 'humidity': 61, 'pressure': 1013, 'wind_speed': 4.8},
        'mettupalayam': {'temp': 27.3, 'humidity': 65, 'pressure': 1012, 'wind_speed': 4.5},
        'pollachi': {'temp': 27.5, 'humidity': 61, 'pressure': 1013, 'wind_speed': 4.7},
        
        # Madurai District & Mandals
        'madurai': {'temp': 28.6, 'humidity': 64, 'pressure': 1013, 'wind_speed': 4.9},
        'madurai mandal': {'temp': 28.6, 'humidity': 64, 'pressure': 1013, 'wind_speed': 4.9},
        'thirumangalam mandal': {'temp': 28.7, 'humidity': 64, 'pressure': 1013, 'wind_speed': 4.8},
        'melur': {'temp': 28.5, 'humidity': 63, 'pressure': 1013, 'wind_speed': 4.9},
        'paravai': {'temp': 28.4, 'humidity': 64, 'pressure': 1013, 'wind_speed': 4.9},
        
        # ============= UTTAR PRADESH =============
        'uttar pradesh': {'temp': 24.5, 'humidity': 52, 'pressure': 1011, 'wind_speed': 3.8},
        # Lucknow District & Mandals
        'lucknow': {'temp': 24.5, 'humidity': 52, 'pressure': 1011, 'wind_speed': 3.8},
        'lucknow mandal': {'temp': 24.5, 'humidity': 52, 'pressure': 1011, 'wind_speed': 3.8},
        'gomti nagar': {'temp': 24.5, 'humidity': 52, 'pressure': 1011, 'wind_speed': 3.8},
        'alambagh': {'temp': 24.6, 'humidity': 53, 'pressure': 1011, 'wind_speed': 3.8},
        'charbagh': {'temp': 24.5, 'humidity': 52, 'pressure': 1011, 'wind_speed': 3.8},
        'malihabad': {'temp': 24.7, 'humidity': 53, 'pressure': 1011, 'wind_speed': 3.8},
        
        # Ghaziabad District & Mandals
        'ghaziabad': {'temp': 23.9, 'humidity': 51, 'pressure': 1011, 'wind_speed': 3.8},
        'ghaziabad mandal': {'temp': 23.9, 'humidity': 51, 'pressure': 1011, 'wind_speed': 3.8},
        'vaishali': {'temp': 23.8, 'humidity': 50, 'pressure': 1011, 'wind_speed': 3.8},
        'indirapuram': {'temp': 23.9, 'humidity': 51, 'pressure': 1011, 'wind_speed': 3.8},
        'murad nagar': {'temp': 24.0, 'humidity': 51, 'pressure': 1011, 'wind_speed': 3.8},
        
        # Noida & NCR
        'noida': {'temp': 23.6, 'humidity': 50, 'pressure': 1011, 'wind_speed': 3.8},
        'noida mandal': {'temp': 23.6, 'humidity': 50, 'pressure': 1011, 'wind_speed': 3.8},
        'greater noida': {'temp': 23.7, 'humidity': 50, 'pressure': 1011, 'wind_speed': 3.8},
        
        # ============= DELHI =============
        'delhi': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'new delhi': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        # South Delhi
        'south delhi': {'temp': 22.4, 'humidity': 44, 'pressure': 1010, 'wind_speed': 3.1},
        'connaught place': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'khan market': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'defence colony': {'temp': 22.4, 'humidity': 44, 'pressure': 1010, 'wind_speed': 3.1},
        'greater kailash': {'temp': 22.4, 'humidity': 44, 'pressure': 1010, 'wind_speed': 3.1},
        'vasant kunj': {'temp': 22.4, 'humidity': 44, 'pressure': 1010, 'wind_speed': 3.1},
        'mehrauli': {'temp': 22.5, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        
        # North Delhi
        'north delhi': {'temp': 22.2, 'humidity': 46, 'pressure': 1010, 'wind_speed': 3.1},
        'shahbad daulatpur': {'temp': 22.2, 'humidity': 46, 'pressure': 1010, 'wind_speed': 3.1},
        'narela': {'temp': 22.1, 'humidity': 47, 'pressure': 1010, 'wind_speed': 3.1},
        'mukherjee nagar': {'temp': 22.2, 'humidity': 46, 'pressure': 1010, 'wind_speed': 3.1},
        
        # East Delhi
        'east delhi': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'preet vihar': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'laxmi nagar': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'patparganj': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        
        # West Delhi
        'west delhi': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'mundka': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'dwarka': {'temp': 22.3, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        'palam': {'temp': 22.2, 'humidity': 45, 'pressure': 1010, 'wind_speed': 3.1},
        
        # ============= RAJASTHAN =============
        'rajasthan': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        # Jaipur District & Mandals
        'jaipur': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        'jaipur mandal': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        'c scheme': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        'bani park': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        'civil lines': {'temp': 31.2, 'humidity': 35, 'pressure': 1008, 'wind_speed': 6.3},
        'sanganer': {'temp': 31.3, 'humidity': 36, 'pressure': 1008, 'wind_speed': 6.2},
        
        # Jodhpur District & Mandals
        'jodhpur': {'temp': 32.1, 'humidity': 32, 'pressure': 1008, 'wind_speed': 6.8},
        'jodhpur mandal': {'temp': 32.1, 'humidity': 32, 'pressure': 1008, 'wind_speed': 6.8},
        'bilara mandal': {'temp': 32.3, 'humidity': 31, 'pressure': 1008, 'wind_speed': 6.9},
        'osian': {'temp': 32.4, 'humidity': 30, 'pressure': 1008, 'wind_speed': 7.0},
        
        # Udaipur District & Mandals
        'udaipur': {'temp': 30.2, 'humidity': 40, 'pressure': 1010, 'wind_speed': 5.5},
        'udaipur mandal': {'temp': 30.2, 'humidity': 40, 'pressure': 1010, 'wind_speed': 5.5},
        'khimelsara': {'temp': 30.3, 'humidity': 41, 'pressure': 1010, 'wind_speed': 5.4},
        'girwa': {'temp': 30.1, 'humidity': 41, 'pressure': 1010, 'wind_speed': 5.5},
        
        # ============= WEST BENGAL =============
        'west bengal': {'temp': 26.8, 'humidity': 70, 'pressure': 1011, 'wind_speed': 4.8},
        # Kolkata District & Mandals
        'kolkata': {'temp': 26.8, 'humidity': 70, 'pressure': 1011, 'wind_speed': 4.8},
        'kolkata mandal': {'temp': 26.8, 'humidity': 70, 'pressure': 1011, 'wind_speed': 4.8},
        'ballygunge': {'temp': 26.8, 'humidity': 70, 'pressure': 1011, 'wind_speed': 4.8},
        'alipur': {'temp': 26.8, 'humidity': 70, 'pressure': 1011, 'wind_speed': 4.8},
        'behala': {'temp': 26.7, 'humidity': 71, 'pressure': 1011, 'wind_speed': 4.7},
        'dakshineswar': {'temp': 26.9, 'humidity': 71, 'pressure': 1011, 'wind_speed': 4.8},
        
        # Asansol District & Mandals
        'asansol': {'temp': 26.1, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        'asansol mandal': {'temp': 26.1, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        'south asansol': {'temp': 26.2, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        
        # Siliguri District & Mandals
        'siliguri': {'temp': 22.8, 'humidity': 72, 'pressure': 1009, 'wind_speed': 3.1},
        'siliguri mandal': {'temp': 22.8, 'humidity': 72, 'pressure': 1009, 'wind_speed': 3.1},
        'jalpaiguri': {'temp': 23.5, 'humidity': 74, 'pressure': 1009, 'wind_speed': 3.0},
        
        # Darjeeling District
        'darjeeling': {'temp': 14.5, 'humidity': 75, 'pressure': 1005, 'wind_speed': 2.5},
        'darjeeling mandal': {'temp': 14.5, 'humidity': 75, 'pressure': 1005, 'wind_speed': 2.5},
        'kurseong': {'temp': 14.2, 'humidity': 76, 'pressure': 1004, 'wind_speed': 2.4},
        
        # ============= GUJARAT =============
        'gujarat': {'temp': 29.8, 'humidity': 58, 'pressure': 1010, 'wind_speed': 5.5},
        # Ahmedabad District & Mandals
        'ahmedabad': {'temp': 29.8, 'humidity': 58, 'pressure': 1010, 'wind_speed': 5.5},
        'ahmedabad mandal': {'temp': 29.8, 'humidity': 58, 'pressure': 1010, 'wind_speed': 5.5},
        'vasna': {'temp': 29.8, 'humidity': 58, 'pressure': 1010, 'wind_speed': 5.5},
        'nikol': {'temp': 29.9, 'humidity': 59, 'pressure': 1010, 'wind_speed': 5.4},
        'viramgam': {'temp': 29.9, 'humidity': 59, 'pressure': 1010, 'wind_speed': 5.4},
        
        # Surat District & Mandals
        'surat': {'temp': 30.2, 'humidity': 60, 'pressure': 1010, 'wind_speed': 5.4},
        'surat mandal': {'temp': 30.2, 'humidity': 60, 'pressure': 1010, 'wind_speed': 5.4},
        'choriasi mandal': {'temp': 30.3, 'humidity': 61, 'pressure': 1010, 'wind_speed': 5.3},
        'palsana': {'temp': 30.1, 'humidity': 60, 'pressure': 1010, 'wind_speed': 5.4},
        
        # ============= HIMACHAL PRADESH =============
        'himachal pradesh': {'temp': 18.5, 'humidity': 55, 'pressure': 1009, 'wind_speed': 3.2},
        # Shimla District & Mandals
        'shimla': {'temp': 18.5, 'humidity': 55, 'pressure': 1009, 'wind_speed': 3.2},
        'shimla mandal': {'temp': 18.5, 'humidity': 55, 'pressure': 1009, 'wind_speed': 3.2},
        'kufri': {'temp': 17.8, 'humidity': 56, 'pressure': 1008, 'wind_speed': 3.3},
        'mashobra': {'temp': 17.5, 'humidity': 57, 'pressure': 1008, 'wind_speed': 3.2},
        
        # Mandi District & Mandals
        'mandi mandal': {'temp': 19.2, 'humidity': 56, 'pressure': 1009, 'wind_speed': 3.1},
        'sarma': {'temp': 19.3, 'humidity': 57, 'pressure': 1009, 'wind_speed': 3.0},
        
        # ============= KERALA =============
        'kerala': {'temp': 27.5, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        # Kochi District & Mandals
        'kochi': {'temp': 27.5, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        'kochi mandal': {'temp': 27.5, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        'mattancherry': {'temp': 27.5, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        'fort kochi': {'temp': 27.5, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        'ernakulathappan': {'temp': 27.6, 'humidity': 76, 'pressure': 1012, 'wind_speed': 4.6},
        'kumbalangi': {'temp': 27.4, 'humidity': 75, 'pressure': 1012, 'wind_speed': 4.7},
        
        # ============= OTHER MAJOR STATES =============
        'telangana': {'temp': 27.2, 'humidity': 60, 'pressure': 1012, 'wind_speed': 4.2},
        'arunachal pradesh': {'temp': 22.1, 'humidity': 75, 'pressure': 1009, 'wind_speed': 3.0},
        'assam': {'temp': 24.6, 'humidity': 72, 'pressure': 1010, 'wind_speed': 3.4},
        'bihar': {'temp': 25.3, 'humidity': 65, 'pressure': 1011, 'wind_speed': 3.9},
        'chhattisgarh': {'temp': 28.1, 'humidity': 61, 'pressure': 1012, 'wind_speed': 4.4},
        'goa': {'temp': 29.5, 'humidity': 72, 'pressure': 1013, 'wind_speed': 5.8},
        'haryana': {'temp': 23.2, 'humidity': 50, 'pressure': 1011, 'wind_speed': 3.6},
        'jharkhand': {'temp': 25.7, 'humidity': 63, 'pressure': 1011, 'wind_speed': 4.2},
        'manipur': {'temp': 23.2, 'humidity': 76, 'pressure': 1009, 'wind_speed': 2.8},
        'meghalaya': {'temp': 23.5, 'humidity': 78, 'pressure': 1010, 'wind_speed': 3.1},
        'mizoram': {'temp': 22.5, 'humidity': 80, 'pressure': 1008, 'wind_speed': 2.7},
        'nagaland': {'temp': 22.8, 'humidity': 74, 'pressure': 1009, 'wind_speed': 2.9},
        'odisha': {'temp': 27.9, 'humidity': 68, 'pressure': 1011, 'wind_speed': 4.6},
        'punjab': {'temp': 20.8, 'humidity': 48, 'pressure': 1012, 'wind_speed': 3.5},
        'sikkim': {'temp': 16.2, 'humidity': 70, 'pressure': 1006, 'wind_speed': 2.3},
        'tripura': {'temp': 25.1, 'humidity': 77, 'pressure': 1010, 'wind_speed': 3.2},
        'uttarakhand': {'temp': 19.8, 'humidity': 56, 'pressure': 1010, 'wind_speed': 3.3},
        'jammu and kashmir': {'temp': 15.3, 'humidity': 58, 'pressure': 1007, 'wind_speed': 2.8},
        'ladakh': {'temp': 8.5, 'humidity': 40, 'pressure': 1005, 'wind_speed': 2.5},
        'madhya pradesh': {'temp': 26.5, 'humidity': 48, 'pressure': 1011, 'wind_speed': 4.1},
        'puducherry': {'temp': 29.1, 'humidity': 70, 'pressure': 1013, 'wind_speed': 5.3},
        
        # International Cities
        'london': {'temp': 8.5, 'humidity': 72, 'pressure': 1013, 'wind_speed': 4.2},
        'new york': {'temp': 5.2, 'humidity': 65, 'pressure': 1015, 'wind_speed': 5.8},
        'tokyo': {'temp': 9.8, 'humidity': 68, 'pressure': 1012, 'wind_speed': 4.9},
        'sydney': {'temp': 26.1, 'humidity': 55, 'pressure': 1018, 'wind_speed': 6.5},
    }
    
    # Check if city is in mock data
    if city in mock_data:
        weather_data = mock_data[city]
        return render_template("index.html",
                               temperature=weather_data['temp'],
                               humidity=weather_data['humidity'],
                               pressure=weather_data['pressure'],
                               wind_speed=weather_data['wind_speed'],
                               prediction_text="")
    
    # Try to fetch from live API
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Check if API key is invalid or city not found
        if 'main' not in data:
            error_msg = data.get('message', 'City not found. Please check spelling.')
            return render_template("index.html", 
                                   temperature=f"Error: {error_msg}",
                                   humidity="N/A",
                                   pressure="N/A",
                                   wind_speed="N/A",
                                   prediction_text="")
        
        temp = data['main']['temp'] - 273.15
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind']['speed']

        return render_template("index.html",
                               temperature=round(temp,2),
                               humidity=humidity,
                               pressure=pressure,
                               wind_speed=wind_speed,
                               prediction_text="")
    except Exception as e:
        return render_template("index.html",
                               temperature=f"Error: {str(e)}",
                               humidity="N/A",
                               pressure="N/A",
                               wind_speed="N/A",
                               prediction_text="")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        theoretical = float(request.form.get('theoretical', 0))
        wind_speed = float(request.form.get('wind_speed', 0))
        
        # Validate inputs
        if theoretical <= 0 or wind_speed < 0:
            error_msg = "Please enter valid positive numbers for Theoretical Power and Wind Speed."
            return render_template("index.html",
                                   temperature="",
                                   humidity="",
                                   pressure="",
                                   wind_speed="",
                                   prediction_text=f"Error: {error_msg}")
        
        prediction = model.predict([[wind_speed, theoretical]])
        
        return render_template("index.html",
                               temperature="",
                               humidity="",
                               pressure="",
                               wind_speed="",
                               prediction_text=f"The energy predicted is {round(prediction[0],2)} KWh")
    except ValueError:
        return render_template("index.html",
                               temperature="",
                               humidity="",
                               pressure="",
                               wind_speed="",
                               prediction_text="Error: Please enter valid numbers for all fields.")
    except Exception as e:
        return render_template("index.html",
                               temperature="",
                               humidity="",
                               pressure="",
                               wind_speed="",
                               prediction_text=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)

if __name__ == "__main__":
    app.run(debug=True)
