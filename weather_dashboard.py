import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random
import math

# Page configuration
st.set_page_config(
    page_title="Weather Intelligence Pro - Simulated",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark professional styling
st.markdown("""
<style>
    :root {
        --primary: #3b82f6;
        --secondary: #8b5cf6;
        --accent: #10b981;
        --warning: #f59e0b;
        --danger: #ef4444;
        --dark-bg: #0f172a;
        --card-bg: #1e293b;
        --text-primary: #f1f5f9;
        --text-secondary: #94a3b8;
        --border-color: #334155;
    }
    
    .stApp {
        background-color: var(--dark-bg);
        color: var(--text-primary);
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        padding: 1rem;
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid var(--primary);
    }
    
    .metric-card {
        background: var(--card-bg);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        border-left: 5px solid var(--primary);
        transition: all 0.3s ease;
        color: var(--text-primary);
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
    }
    
    .highlight-card {
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        color: white;
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 10px 25px rgba(37, 99, 235, 0.3);
    }
    
    .weather-icon {
        font-size: 4rem;
        text-align: center;
        margin: 1rem 0;
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 600;
        margin: 0.25rem;
        background: var(--primary);
        color: white;
    }
    
    .temp-badge { background: linear-gradient(135deg, #f97316, #ea580c); }
    .wind-badge { background: linear-gradient(135deg, #0ea5e9, #0284c7); }
    .rain-badge { background: linear-gradient(135deg, #3b82f6, #1d4ed8); }
    
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--dark-bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--primary);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--secondary);
    }
    
    .stSelectbox > div > div {
        background-color: var(--card-bg) !important;
        color: var(--text-primary) !important;
    }
    
    .stDataFrame {
        background-color: var(--card-bg) !important;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# Complete City Database (All Countries + Major Cities)
# =============================================================================
CITY_DB = {
    "Afghanistan": ["Kabul", "Kandahar", "Herat", "Mazar-i-Sharif"],
    "Albania": ["Tirana", "Durrës", "Vlorë", "Shkodër"],
    "Algeria": ["Algiers", "Oran", "Constantine", "Annaba"],
    "Andorra": ["Andorra la Vella", "Escaldes-Engordany", "Encamp"],
    "Angola": ["Luanda", "Lubango", "Benguela", "Huambo"],
    "Antigua and Barbuda": ["St. John's", "All Saints", "Liberta"],
    "Argentina": ["Buenos Aires", "Córdoba", "Rosario", "Mendoza", "La Plata"],
    "Armenia": ["Yerevan", "Gyumri", "Vanadzor", "Vagharshapat"],
    "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Canberra", "Hobart", "Darwin"],
    "Austria": ["Vienna", "Graz", "Linz", "Salzburg", "Innsbruck"],
    "Azerbaijan": ["Baku", "Ganja", "Sumqayit", "Mingachevir"],
    "Bahamas": ["Nassau", "Freeport", "West End", "Coopers Town"],
    "Bahrain": ["Manama", "Muharraq", "Riffa", "Hamad Town"],
    "Bangladesh": ["Dhaka", "Chittagong", "Khulna", "Rajshahi", "Sylhet"],
    "Barbados": ["Bridgetown", "Speightstown", "Oistins", "Holetown"],
    "Belarus": ["Minsk", "Gomel", "Mogilev", "Vitebsk", "Grodno"],
    "Belgium": ["Brussels", "Antwerp", "Ghent", "Charleroi", "Liège"],
    "Belize": ["Belize City", "San Ignacio", "Belmopan", "Orange Walk"],
    "Benin": ["Cotonou", "Porto-Novo", "Parakou", "Djougou"],
    "Bhutan": ["Thimphu", "Phuntsholing", "Punakha", "Wangdue Phodrang"],
    "Bolivia": ["La Paz", "Santa Cruz", "Cochabamba", "Oruro", "Sucre"],
    "Bosnia and Herzegovina": ["Sarajevo", "Banja Luka", "Tuzla", "Zenica"],
    "Botswana": ["Gaborone", "Francistown", "Molepolole", "Maun"],
    "Brazil": ["São Paulo", "Rio de Janeiro", "Brasília", "Salvador", "Fortaleza", "Belo Horizonte", "Manaus", "Curitiba", "Recife", "Porto Alegre"],
    "Brunei": ["Bandar Seri Begawan", "Kuala Belait", "Seria", "Tutong"],
    "Bulgaria": ["Sofia", "Plovdiv", "Varna", "Burgas", "Ruse"],
    "Burkina Faso": ["Ouagadougou", "Bobo-Dioulasso", "Koudougou", "Ouahigouya"],
    "Burundi": ["Bujumbura", "Gitega", "Ngozi", "Ruyigi"],
    "Cambodia": ["Phnom Penh", "Siem Reap", "Battambang", "Sihanoukville"],
    "Cameroon": ["Yaoundé", "Douala", "Garoua", "Bamenda", "Maroua"],
    "Canada": ["Toronto", "Montreal", "Vancouver", "Calgary", "Edmonton", "Ottawa", "Winnipeg", "Quebec City", "Hamilton", "Halifax"],
    "Cape Verde": ["Praia", "Mindelo", "Santa Maria", "São Filipe"],
    "Central African Republic": ["Bangui", "Bimbo", "Berbérati", "Bossangoa"],
    "Chad": ["N'Djamena", "Moundou", "Sarh", "Abeche"],
    "Chile": ["Santiago", "Valparaíso", "Concepción", "La Serena", "Antofagasta"],
    "China": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen", "Chengdu", "Tianjin", "Wuhan", "Xi'an", "Hangzhou", "Chongqing", "Nanjing", "Shenyang"],
    "Colombia": ["Bogotá", "Medellín", "Cali", "Barranquilla", "Cartagena", "Bucaramanga", "Pereira", "Santa Marta"],
    "Comoros": ["Moroni", "Mutsamudu", "Fomboni", "Domoni"],
    "Congo": ["Brazzaville", "Pointe-Noire", "Dolisie", "Nkayi"],
    "Costa Rica": ["San José", "Limón", "Alajuela", "Heredia", "Liberia"],
    "Croatia": ["Zagreb", "Split", "Rijeka", "Osijek", "Dubrovnik"],
    "Cuba": ["Havana", "Santiago de Cuba", "Camagüey", "Holguín", "Santa Clara"],
    "Cyprus": ["Nicosia", "Limassol", "Larnaca", "Famagusta", "Paphos"],
    "Czech Republic": ["Prague", "Brno", "Ostrava", "Plzeň", "Liberec"],
    "Denmark": ["Copenhagen", "Aarhus", "Odense", "Aalborg", "Esbjerg"],
    "Djibouti": ["Djibouti City", "Ali Sabieh", "Tadjoura", "Obock"],
    "Dominica": ["Roseau", "Portsmouth", "Marigot", "Berekua"],
    "Dominican Republic": ["Santo Domingo", "Santiago", "La Romana", "San Pedro de Macorís"],
    "East Timor": ["Dili", "Baucau", "Same", "Liquiçá"],
    "Ecuador": ["Quito", "Guayaquil", "Cuenca", "Santo Domingo", "Manta"],
    "Egypt": ["Cairo", "Alexandria", "Giza", "Luxor", "Aswan", "Port Said", "Suez"],
    "El Salvador": ["San Salvador", "Santa Ana", "San Miguel", "Soyapango"],
    "Equatorial Guinea": ["Malabo", "Bata", "Ebebiyin", "Aconibe"],
    "Eritrea": ["Asmara", "Keren", "Massawa", "Assab"],
    "Estonia": ["Tallinn", "Tartu", "Narva", "Pärnu", "Kohtla-Järve"],
    "Eswatini": ["Mbabane", "Manzini", "Lobamba", "Siteki"],
    "Ethiopia": ["Addis Ababa", "Dire Dawa", "Mekelle", "Gondar", "Bahir Dar"],
    "Fiji": ["Suva", "Nadi", "Lautoka", "Labasa"],
    "Finland": ["Helsinki", "Espoo", "Tampere", "Vantaa", "Oulu"],
    "France": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille"],
    "Gabon": ["Libreville", "Port-Gentil", "Franceville", "Oyem"],
    "Gambia": ["Banjul", "Serekunda", "Brikama", "Bakau"],
    "Georgia": ["Tbilisi", "Batumi", "Kutaisi", "Rustavi"],
    "Germany": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt", "Stuttgart", "Düsseldorf", "Dortmund", "Essen", "Leipzig"],
    "Ghana": ["Accra", "Kumasi", "Tamale", "Sekondi-Takoradi", "Cape Coast"],
    "Greece": ["Athens", "Thessaloniki", "Patras", "Heraklion", "Larissa"],
    "Grenada": ["St. George's", "Gouyave", "Grenville", "Victoria"],
    "Guatemala": ["Guatemala City", "Mixco", "Villa Nueva", "Quetzaltenango"],
    "Guinea": ["Conakry", "Nzérékoré", "Kankan", "Kindia"],
    "Guinea-Bissau": ["Bissau", "Bafatá", "Gabú", "Bissorã"],
    "Guyana": ["Georgetown", "Linden", "New Amsterdam", "Bartica"],
    "Haiti": ["Port-au-Prince", "Cap-Haïtien", "Jacmel", "Gonaïves"],
    "Honduras": ["Tegucigalpa", "San Pedro Sula", "Choloma", "La Ceiba"],
    "Hungary": ["Budapest", "Debrecen", "Szeged", "Miskolc", "Pécs"],
    "Iceland": ["Reykjavik", "Kópavogur", "Hafnarfjörður", "Akureyri"],
    "India": ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Ahmedabad", "Chennai", "Kolkata", "Pune", "Jaipur", "Lucknow", "Nagpur", "Indore"],
    "Indonesia": ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Makassar", "Palembang", "Denpasar"],
    "Iran": ["Tehran", "Mashhad", "Isfahan", "Karaj", "Shiraz", "Tabriz", "Qom", "Ahvaz"],
    "Iraq": ["Baghdad", "Basra", "Mosul", "Erbil", "Kirkuk", "Najaf"],
    "Ireland": ["Dublin", "Cork", "Limerick", "Galway", "Waterford"],
    "Israel": ["Jerusalem", "Tel Aviv", "Haifa", "Rishon LeZion", "Petah Tikva"],
    "Italy": ["Rome", "Milan", "Naples", "Turin", "Palermo", "Genoa", "Bologna", "Florence", "Venice", "Verona"],
    "Jamaica": ["Kingston", "Montego Bay", "Spanish Town", "Portmore"],
    "Japan": ["Tokyo", "Yokohama", "Osaka", "Nagoya", "Sapporo", "Fukuoka", "Kobe", "Kyoto", "Kawasaki", "Saitama"],
    "Jordan": ["Amman", "Zarqa", "Irbid", "Russeifa", "Aqaba"],
    "Kazakhstan": ["Almaty", "Nur-Sultan", "Shymkent", "Karaganda", "Aktobe"],
    "Kenya": ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
    "Kiribati": ["Tarawa", "Betio", "Bikenibeu", "Taburao"],
    "Kuwait": ["Kuwait City", "Al Ahmadi", "Hawalli", "Salmiya"],
    "Kyrgyzstan": ["Bishkek", "Osh", "Jalal-Abad", "Karakol"],
    "Laos": ["Vientiane", "Luang Prabang", "Savannakhet", "Pakse"],
    "Latvia": ["Riga", "Daugavpils", "Liepāja", "Jelgava", "Jūrmala"],
    "Lebanon": ["Beirut", "Tripoli", "Sidon", "Tyre", "Byblos"],
    "Lesotho": ["Maseru", "Teyateyaneng", "Mafeteng", "Hlotse"],
    "Liberia": ["Monrovia", "Gbarnga", "Buchanan", "Harper"],
    "Libya": ["Tripoli", "Benghazi", "Misrata", "Bayda", "Tobruk"],
    "Liechtenstein": ["Vaduz", "Schaan", "Balzers", "Triesen"],
    "Lithuania": ["Vilnius", "Kaunas", "Klaipėda", "Šiauliai", "Panevėžys"],
    "Luxembourg": ["Luxembourg City", "Esch-sur-Alzette", "Differdange", "Dudelange"],
    "Madagascar": ["Antananarivo", "Toamasina", "Antsirabe", "Fianarantsoa"],
    "Malawi": ["Lilongwe", "Blantyre", "Mzuzu", "Zomba"],
    "Malaysia": ["Kuala Lumpur", "George Town", "Johor Bahru", "Ipoh", "Kuching", "Kota Kinabalu", "Shah Alam"],
    "Maldives": ["Malé", "Addu City", "Fuvahmulah", "Kulhudhuffushi"],
    "Mali": ["Bamako", "Sikasso", "Mopti", "Koutiala", "Timbuktu"],
    "Malta": ["Valletta", "Birkirkara", "Mosta", "Qormi", "Sliema"],
    "Marshall Islands": ["Majuro", "Ebeye", "Jabor", "Wotje"],
    "Mauritania": ["Nouakchott", "Nouadhibou", "Kiffa", "Kaédi"],
    "Mauritius": ["Port Louis", "Curepipe", "Quatre Bornes", "Vacoas-Phoenix"],
    "Mexico": ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Tijuana", "León", "Ciudad Juárez", "Cancún", "Mérida", "Querétaro"],
    "Micronesia": ["Palikir", "Weno", "Colonia", "Tofol"],
    "Moldova": ["Chișinău", "Tiraspol", "Bălți", "Bender"],
    "Monaco": ["Monaco-Ville", "Monte Carlo", "La Condamine", "Fontvieille"],
    "Mongolia": ["Ulaanbaatar", "Erdenet", "Darkhan", "Choibalsan"],
    "Montenegro": ["Podgorica", "Nikšić", "Pljevlja", "Bijelo Polje"],
    "Morocco": ["Casablanca", "Rabat", "Fes", "Marrakech", "Tangier", "Agadir", "Meknes", "Oujda"],
    "Mozambique": ["Maputo", "Matola", "Beira", "Nampula", "Chimoio"],
    "Myanmar": ["Yangon", "Mandalay", "Naypyidaw", "Mawlamyine", "Bago"],
    "Namibia": ["Windhoek", "Rundu", "Walvis Bay", "Oshakati"],
    "Nauru": ["Yaren", "Denigomodu", "Meneng", "Aiwo"],
    "Nepal": ["Kathmandu", "Pokhara", "Lalitpur", "Bharatpur", "Biratnagar"],
    "Netherlands": ["Amsterdam", "Rotterdam", "The Hague", "Utrecht", "Eindhoven", "Groningen", "Maastricht"],
    "New Zealand": ["Auckland", "Wellington", "Christchurch", "Hamilton", "Tauranga", "Dunedin"],
    "Nicaragua": ["Managua", "León", "Granada", "Masaya", "Chinandega"],
    "Niger": ["Niamey", "Zinder", "Maradi", "Agadez", "Tahoua"],
    "Nigeria": ["Lagos", "Kano", "Ibadan", "Abuja", "Port Harcourt", "Benin City", "Maiduguri", "Zaria"],
    "North Korea": ["Pyongyang", "Hamhung", "Chongjin", "Nampo", "Wonsan"],
    "North Macedonia": ["Skopje", "Bitola", "Kumanovo", "Prilep", "Tetovo"],
    "Norway": ["Oslo", "Bergen", "Trondheim", "Stavanger", "Drammen"],
    "Oman": ["Muscat", "Seeb", "Salalah", "Sohar", "Nizwa"],
    "Pakistan": ["Karachi", "Lahore", "Faisalabad", "Rawalpindi", "Multan", "Gujranwala", "Hyderabad", "Peshawar"],
    "Palau": ["Ngerulmud", "Koror", "Meyungs", "Kloulklubed"],
    "Palestine": ["Gaza", "Hebron", "Nablus", "Ramallah", "Jenin"],
    "Panama": ["Panama City", "San Miguelito", "Tocumen", "David", "Colón"],
    "Papua New Guinea": ["Port Moresby", "Lae", "Mount Hagen", "Madang"],
    "Paraguay": ["Asunción", "Ciudad del Este", "San Lorenzo", "Encarnación"],
    "Peru": ["Lima", "Arequipa", "Trujillo", "Chiclayo", "Cusco", "Piura", "Iquitos"],
    "Philippines": ["Manila", "Quezon City", "Davao City", "Cebu City", "Zamboanga City", "Bacolod", "Iloilo City"],
    "Poland": ["Warsaw", "Kraków", "Łódź", "Wrocław", "Poznań", "Gdańsk", "Szczecin", "Lublin"],
    "Portugal": ["Lisbon", "Porto", "Braga", "Coimbra", "Funchal", "Faro"],
    "Qatar": ["Doha", "Al Rayyan", "Umm Salal", "Al Wakrah", "Al Khor"],
    "Romania": ["Bucharest", "Cluj-Napoca", "Timișoara", "Iași", "Constanța", "Craiova"],
    "Russia": ["Moscow", "Saint Petersburg", "Novosibirsk", "Yekaterinburg", "Kazan", "Nizhny Novgorod", "Chelyabinsk", "Samara", "Omsk", "Rostov-on-Don"],
    "Rwanda": ["Kigali", "Butare", "Gitarama", "Ruhengeri", "Gisenyi"],
    "Saint Kitts and Nevis": ["Basseterre", "Charlestown", "Sandy Point Town"],
    "Saint Lucia": ["Castries", "Gros Islet", "Vieux Fort", "Micoud"],
    "Saint Vincent and the Grenadines": ["Kingstown", "Georgetown", "Barrouallie"],
    "Samoa": ["Apia", "Vaitele", "Faleasiu", "Vailele"],
    "San Marino": ["San Marino", "Serravalle", "Borgo Maggiore", "Domagnano"],
    "Sao Tome and Principe": ["São Tomé", "Santo António", "Neves", "Trindade"],
    "Saudi Arabia": ["Riyadh", "Jeddah", "Mecca", "Medina", "Dammam", "Taif", "Tabuk", "Buraidah"],
    "Senegal": ["Dakar", "Thiès", "Kaolack", "Ziguinchor", "Saint-Louis"],
    "Serbia": ["Belgrade", "Novi Sad", "Niš", "Kragujevac", "Subotica"],
    "Seychelles": ["Victoria", "Anse Boileau", "Anse Royale", "Beau Vallon"],
    "Sierra Leone": ["Freetown", "Bo", "Kenema", "Makeni", "Koidu"],
    "Singapore": ["Singapore"],
    "Slovakia": ["Bratislava", "Košice", "Prešov", "Žilina", "Banská Bystrica"],
    "Slovenia": ["Ljubljana", "Maribor", "Celje", "Kranj", "Velenje"],
    "Solomon Islands": ["Honiara", "Gizo", "Auki", "Kirakira"],
    "Somalia": ["Mogadishu", "Hargeisa", "Kismayo", "Garoowe", "Bosaso"],
    "South Africa": ["Johannesburg", "Cape Town", "Durban", "Pretoria", "Port Elizabeth", "Bloemfontein", "East London", "Polokwane"],
    "South Korea": ["Seoul", "Busan", "Incheon", "Daegu", "Daejeon", "Gwangju", "Suwon", "Ulsan"],
    "South Sudan": ["Juba", "Malakal", "Wau", "Yei", "Aweil"],
    "Spain": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza", "Málaga", "Murcia", "Palma", "Bilbao", "Alicante"],
    "Sri Lanka": ["Colombo", "Kandy", "Galle", "Jaffna", "Negombo"],
    "Sudan": ["Khartoum", "Omdurman", "Port Sudan", "Kassala", "Nyala"],
    "Suriname": ["Paramaribo", "Lelydorp", "Nieuw Nickerie", "Moengo"],
    "Sweden": ["Stockholm", "Gothenburg", "Malmö", "Uppsala", "Västerås", "Örebro", "Linköping"],
    "Switzerland": ["Zurich", "Geneva", "Basel", "Lausanne", "Bern", "Winterthur"],
    "Syria": ["Damascus", "Aleppo", "Homs", "Latakia", "Hama"],
    "Taiwan": ["Taipei", "Kaohsiung", "Taichung", "Tainan", "Banqiao", "Hsinchu"],
    "Tajikistan": ["Dushanbe", "Khujand", "Kulob", "Bokhtar", "Istaravshan"],
    "Tanzania": ["Dar es Salaam", "Mwanza", "Zanzibar City", "Arusha", "Mbeya", "Morogoro"],
    "Thailand": ["Bangkok", "Nonthaburi", "Pak Kret", "Chiang Mai", "Hat Yai", "Phuket", "Pattaya"],
    "Togo": ["Lomé", "Sokodé", "Kara", "Kpalimé", "Atakpamé"],
    "Tonga": ["Nukuʻalofa", "Neiafu", "Pangai", "Ohonua"],
    "Trinidad and Tobago": ["Port of Spain", "San Fernando", "Chaguanas", "Arima"],
    "Tunisia": ["Tunis", "Sfax", "Sousse", "Kairouan", "Bizerte"],
    "Turkey": ["Istanbul", "Ankara", "Izmir", "Bursa", "Antalya", "Adana", "Gaziantep", "Konya"],
    "Turkmenistan": ["Ashgabat", "Türkmenabat", "Daşoguz", "Mary", "Balkanabat"],
    "Tuvalu": ["Funafuti", "Asau", "Savave", "Tanrake"],
    "Uganda": ["Kampala", "Gulu", "Lira", "Mbarara", "Jinja"],
    "Ukraine": ["Kyiv", "Kharkiv", "Odesa", "Dnipro", "Donetsk", "Zaporizhzhia", "Lviv", "Kryvyi Rih"],
    "United Arab Emirates": ["Dubai", "Abu Dhabi", "Sharjah", "Al Ain", "Ajman"],
    "United Kingdom": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool", "Leeds", "Edinburgh", "Bristol", "Cardiff", "Belfast"],
    "United States": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose", "Austin", "Boston", "Miami", "Seattle", "Denver"],
    "Uruguay": ["Montevideo", "Salto", "Paysandú", "Las Piedras", "Rivera"],
    "Uzbekistan": ["Tashkent", "Samarkand", "Bukhara", "Namangan", "Andijan"],
    "Vanuatu": ["Port Vila", "Luganville", "Isangel", "Saratamata"],
    "Vatican City": ["Vatican City"],
    "Venezuela": ["Caracas", "Maracaibo", "Valencia", "Barquisimeto", "Maracay", "Ciudad Guayana"],
    "Vietnam": ["Ho Chi Minh City", "Hanoi", "Da Nang", "Hai Phong", "Can Tho", "Bien Hoa"],
    "Yemen": ["Sana'a", "Aden", "Taiz", "Hodeidah", "Ibb"],
    "Zambia": ["Lusaka", "Kitwe", "Ndola", "Kabwe", "Chingola"],
    "Zimbabwe": ["Harare", "Bulawayo", "Chitungwiza", "Mutare", "Gweru"]
}

# Approximate country centers (used for coordinate simulation)
COUNTRY_CENTERS = {
    "United States": (39.8283, -98.5795),
    "Canada": (56.1304, -106.3468),
    "Mexico": (23.6345, -102.5528),
    "Brazil": (-14.2350, -51.9253),
    "Argentina": (-38.4161, -63.6167),
    "United Kingdom": (55.3781, -3.4360),
    "France": (46.2276, 2.2137),
    "Germany": (51.1657, 10.4515),
    "Italy": (41.8719, 12.5674),
    "Spain": (40.4637, -3.7492),
    "Russia": (61.5240, 105.3188),
    "China": (35.8617, 104.1954),
    "India": (20.5937, 78.9629),
    "Australia": (-25.2744, 133.7751),
    "Japan": (36.2048, 138.2529),
    "South Africa": (-30.5595, 22.9375),
    "Egypt": (26.8206, 30.8025),
    "Nigeria": (9.0820, 8.6753),
    "Kenya": (-1.2864, 36.8172),
}
DEFAULT_CENTER = (20.0, 0.0)

# Weather condition icons and characteristics
WEATHER_TYPES = {
    "Clear": {"icon": "☀️", "temp_range": (18, 32), "humidity_range": (30, 50), "clouds": (0, 10)},
    "Partly Cloudy": {"icon": "⛅", "temp_range": (15, 28), "humidity_range": (40, 60), "clouds": (20, 50)},
    "Cloudy": {"icon": "☁️", "temp_range": (12, 25), "humidity_range": (50, 70), "clouds": (60, 90)},
    "Rain": {"icon": "🌧️", "temp_range": (10, 22), "humidity_range": (70, 90), "clouds": (80, 100)},
    "Thunderstorm": {"icon": "⛈️", "temp_range": (8, 20), "humidity_range": (80, 95), "clouds": (90, 100)},
    "Snow": {"icon": "❄️", "temp_range": (-5, 5), "humidity_range": (60, 80), "clouds": (70, 100)},
    "Fog": {"icon": "🌫️", "temp_range": (5, 15), "humidity_range": (85, 100), "clouds": (100, 100)},
    "Windy": {"icon": "💨", "temp_range": (10, 25), "humidity_range": (40, 60), "clouds": (10, 40)}
}

# =============================================================================
# Weather generation functions
# =============================================================================
def get_city_coordinates(country, city):
    """Simulate coordinates for a city based on country center + random offset."""
    center = COUNTRY_CENTERS.get(country, DEFAULT_CENTER)
    lat_offset = random.uniform(-5, 5)
    lon_offset = random.uniform(-5, 5)
    lat = center[0] + lat_offset
    lon = center[1] + lon_offset
    return lat, lon

def get_season_factor(lat, date):
    """Return a seasonal temperature adjustment based on latitude and date."""
    year_day = date.timetuple().tm_yday
    angle = 2 * math.pi * (year_day - 80) / 365  # approx spring equinox as zero
    if lat < 0:
        angle += math.pi  # southern hemisphere offset
    amplitude = 5 + 10 * (abs(lat) / 90)
    return amplitude * math.cos(angle)

def get_base_temperature(lat):
    """Base temperature from latitude (equator hot, poles cold)."""
    return 30 * (1 - abs(lat) / 90) - 10

def generate_current_weather(country, city, units='metric'):
    """Generate realistic current weather for a given city."""
    lat, lon = get_city_coordinates(country, city)
    now = datetime.now()
    base_temp = get_base_temperature(lat)
    seasonal = get_season_factor(lat, now)
    hour = now.hour
    time_factor = -3 + 6 * math.sin(math.pi * (hour - 6) / 12)
    mean_temp = base_temp + seasonal + time_factor

    # Choose weather condition based on climate zones
    if abs(lat) < 15:  # tropical
        weights = [0.2, 0.3, 0.2, 0.2, 0.1, 0.0, 0.0, 0.0]
    elif abs(lat) > 60:  # polar
        weights = [0.1, 0.2, 0.3, 0.1, 0.0, 0.2, 0.1, 0.0]
    elif 30 < abs(lat) < 50:  # temperate
        weights = [0.3, 0.3, 0.2, 0.1, 0.05, 0.0, 0.05, 0.0]
    else:  # arid/semi-arid
        weights = [0.5, 0.3, 0.1, 0.05, 0.0, 0.0, 0.0, 0.05]

    condition = random.choices(list(WEATHER_TYPES.keys()), weights=weights)[0]
    weather_info = WEATHER_TYPES[condition]

    temp = mean_temp + random.uniform(-2, 2)
    temp = max(weather_info["temp_range"][0], min(weather_info["temp_range"][1], temp))

    feels_like = temp + random.uniform(-2, 2)
    humidity = random.randint(*weather_info["humidity_range"])
    pressure = random.randint(980, 1030)
    wind_speed = round(random.uniform(0, 12), 1)
    wind_deg = random.randint(0, 360)
    clouds = random.randint(*weather_info["clouds"])
    visibility = random.randint(1000, 20000)

    rain = {}
    snow = {}
    if condition == "Rain":
        rain = {"1h": round(random.uniform(0.2, 5), 1)}
    elif condition == "Snow":
        snow = {"1h": round(random.uniform(0.2, 3), 1)}
    elif condition == "Thunderstorm":
        rain = {"1h": round(random.uniform(2, 10), 1)}

    sunrise = datetime(now.year, now.month, now.day, 6, 0) + timedelta(hours=random.randint(-1, 1))
    sunset = datetime(now.year, now.month, now.day, 18, 0) + timedelta(hours=random.randint(-1, 1))

    weather_data = {
        "name": city,
        "country": country,
        "coord": {"lat": lat, "lon": lon},
        "weather": [{
            "main": condition,
            "description": condition.lower(),
            "icon": weather_info["icon"]
        }],
        "main": {
            "temp": round(temp, 1),
            "feels_like": round(feels_like, 1),
            "temp_min": round(temp - random.uniform(1, 3), 1),
            "temp_max": round(temp + random.uniform(1, 3), 1),
            "pressure": pressure,
            "humidity": humidity,
            "sea_level": pressure + random.randint(-5, 5),
            "grnd_level": pressure - random.randint(0, 10)
        },
        "wind": {
            "speed": wind_speed,
            "deg": wind_deg,
            "gust": round(wind_speed + random.uniform(0, 5), 1)
        },
        "clouds": {"all": clouds},
        "rain": rain,
        "snow": snow,
        "visibility": visibility,
        "dt": int(now.timestamp()),
        "sys": {
            "country": country[:2].upper(),
            "sunrise": int(sunrise.timestamp()),
            "sunset": int(sunset.timestamp())
        },
        "timezone": 0
    }
    return weather_data

def generate_forecast(weather_data, days=5):
    """Generate a 5-day forecast (3-hour steps) based on current weather pattern."""
    forecast = []
    base_time = datetime.now()
    lat = weather_data["coord"]["lat"]
    for day in range(days):
        for hour in [0, 3, 6, 9, 12, 15, 18, 21]:
            forecast_time = base_time + timedelta(days=day, hours=hour)
            seasonal = get_season_factor(lat, forecast_time)
            base_temp = get_base_temperature(lat)
            time_factor = -3 + 6 * math.sin(math.pi * (hour - 6) / 12)
            mean_temp = base_temp + seasonal + time_factor
            current_cond = weather_data["weather"][0]["main"]
            if random.random() < 0.2:
                condition = random.choice(list(WEATHER_TYPES.keys()))
            else:
                condition = current_cond
            weather_info = WEATHER_TYPES[condition]
            temp = mean_temp + random.uniform(-3, 3)
            temp = max(weather_info["temp_range"][0], min(weather_info["temp_range"][1], temp))
            forecast.append({
                "dt": int(forecast_time.timestamp()),
                "dt_txt": forecast_time.strftime("%Y-%m-%d %H:%M:%S"),
                "main_temp": round(temp, 1),
                "main_feels_like": round(temp + random.uniform(-2, 1), 1),
                "main_temp_min": round(temp - random.uniform(1, 2), 1),
                "main_temp_max": round(temp + random.uniform(1, 2), 1),
                "main_pressure": random.randint(980, 1030),
                "main_humidity": random.randint(*weather_info["humidity_range"]),
                "weather_main": condition,
                "weather_description": condition.lower(),
                "weather_icon": weather_info["icon"],
                "clouds_all": random.randint(*weather_info["clouds"]),
                "wind_speed": round(random.uniform(0, 12), 1),
                "wind_deg": random.randint(0, 360),
                "visibility": random.randint(5000, 20000),
                "pop": round(random.uniform(0, 0.5), 1) if condition in ["Rain", "Thunderstorm"] else 0.0,
                "rain_3h": round(random.uniform(0, 5), 1) if condition in ["Rain", "Thunderstorm"] else 0.0,
                "snow_3h": round(random.uniform(0, 2), 1) if condition == "Snow" else 0.0
            })
    return forecast

def generate_historical(weather_data, days=7):
    """Generate historical weather data for the past days."""
    hist = []
    base_temp = weather_data["main"]["temp"]
    lat = weather_data["coord"]["lat"]
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        seasonal = get_season_factor(lat, date)
        base = get_base_temperature(lat)
        mean_temp = base + seasonal + random.uniform(-2, 2)
        hist.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Max Temp (°C)": round(mean_temp + random.uniform(2, 5), 1),
            "Min Temp (°C)": round(mean_temp - random.uniform(2, 5), 1),
            "Avg Temp (°C)": round(mean_temp, 1),
            "Precipitation (mm)": round(random.uniform(0, 15), 1),
            "Humidity (%)": random.randint(40, 85),
            "Wind Speed (km/h)": round(random.uniform(5, 25), 1),
            "Condition": random.choice(list(WEATHER_TYPES.keys()))
        })
    return pd.DataFrame(hist).sort_values("Date")

def generate_air_quality():
    """Generate simulated air quality data."""
    aqi = random.randint(20, 150)
    if aqi <= 50:
        level = "Good"
        color = "#00E400"
    elif aqi <= 100:
        level = "Moderate"
        color = "#FFFF00"
    elif aqi <= 150:
        level = "Unhealthy for Sensitive"
        color = "#FF7E00"
    else:
        level = "Unhealthy"
        color = "#FF0000"
    return {
        "aqi": aqi,
        "level": level,
        "color": color,
        "components": {
            "pm2_5": round(random.uniform(5, 60), 1),
            "pm10": round(random.uniform(10, 100), 1),
            "co": round(random.uniform(200, 1000), 1),
            "no2": round(random.uniform(10, 100), 1),
            "o3": round(random.uniform(20, 150), 1),
            "so2": round(random.uniform(0, 50), 1)
        }
    }

# =============================================================================
# Streamlit App
# =============================================================================

st.markdown('<h1 class="main-header">🌤️ Weather Intelligence Pro (Simulated)</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 🔍 Location Settings")
    countries = sorted(CITY_DB.keys())
    selected_country = st.selectbox("Select Country", countries, index=countries.index("United States") if "United States" in countries else 0)
    cities = sorted(CITY_DB[selected_country])
    selected_city = st.selectbox("Select City", cities, index=0)

    units = st.radio("Units", ["Metric (°C, m/s)", "Imperial (°F, mph)"], horizontal=True)
    temp_unit = "°C" if "Metric" in units else "°F"
    speed_unit = "m/s" if "Metric" in units else "mph"

    st.markdown("---")
    st.markdown("### 📊 Display Options")
    show_air_quality = st.checkbox("Show Air Quality", value=True)
    show_forecast_charts = st.checkbox("Interactive Forecast Charts", value=True)

    if st.button("🔄 Generate New Data", type="primary", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    with st.expander("ℹ️ About This App"):
        st.markdown("""
        **Weather Intelligence Pro (Simulated)**

        This app generates realistic weather data for any city worldwide **without using an external API**.

        Features:
        - All countries and major cities included
        - Realistic temperature based on latitude and season
        - Dynamic weather conditions
        - 5-day forecast, air quality, historical data
        - Beautiful dark-themed UI

        All data is simulated on-the-fly for demonstration.
        """)

# Generate data for selected location
weather_data = generate_current_weather(selected_country, selected_city)
forecast_data = generate_forecast(weather_data)
historical_data = generate_historical(weather_data)
air_quality = generate_air_quality()

# Convert units if needed
if "Imperial" in units:
    def c_to_f(c): return c * 9/5 + 32
    weather_data["main"]["temp"] = c_to_f(weather_data["main"]["temp"])
    weather_data["main"]["feels_like"] = c_to_f(weather_data["main"]["feels_like"])
    weather_data["main"]["temp_min"] = c_to_f(weather_data["main"]["temp_min"])
    weather_data["main"]["temp_max"] = c_to_f(weather_data["main"]["temp_max"])
    for f in forecast_data:
        f["main_temp"] = c_to_f(f["main_temp"])
        f["main_feels_like"] = c_to_f(f["main_feels_like"])
        f["main_temp_min"] = c_to_f(f["main_temp_min"])
        f["main_temp_max"] = c_to_f(f["main_temp_max"])
    weather_data["wind"]["speed"] *= 2.23694
    weather_data["wind"]["gust"] *= 2.23694
    for f in forecast_data:
        f["wind_speed"] *= 2.23694

# Display
st.markdown(f'## 📍 Current Weather in {selected_city}, {selected_country}')

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="highlight-card">', unsafe_allow_html=True)
    icon = weather_data["weather"][0]["icon"]
    st.markdown(f'<div class="weather-icon">{icon}</div>', unsafe_allow_html=True)
    st.markdown(f"### {weather_data['main']['temp']:.1f}{temp_unit}")
    st.markdown(f"**{weather_data['weather'][0]['main']}**")
    st.markdown(f"*Feels like {weather_data['main']['feels_like']:.1f}{temp_unit}*")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown("### 💧 Humidity")
    humidity = weather_data['main']['humidity']
    st.markdown(f"# {humidity}%")
    st.progress(humidity / 100)
    if humidity < 30:
        st.markdown('<span class="badge">Low Humidity</span>', unsafe_allow_html=True)
    elif humidity < 60:
        st.markdown('<span class="badge">Comfortable</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="badge">High Humidity</span>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown("### 💨 Wind")
    wind_speed = weather_data['wind']['speed']
    wind_dir = weather_data['wind']['deg']
    directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    dir_idx = round(wind_dir / 45) % 8
    direction = directions[dir_idx]
    st.markdown(f"# {wind_speed:.1f} {speed_unit}")
    st.markdown(f"**Direction:** {direction} ({wind_dir}°)")
    if wind_speed > 10:
        st.markdown('<span class="badge wind-badge">Strong Wind</span>', unsafe_allow_html=True)
    elif wind_speed > 5:
        st.markdown('<span class="badge wind-badge">Moderate Wind</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="badge wind-badge">Light Wind</span>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown("### 📊 Pressure")
    pressure = weather_data['main']['pressure']
    st.markdown(f"# {pressure} hPa")
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pressure,
        domain={'x': [0,1], 'y': [0,1]},
        gauge={
            'axis': {'range': [950, 1050]},
            'bar': {'color': "#3b82f6"},
            'steps': [
                {'range': [950, 980], 'color': "#475569"},
                {'range': [980, 1010], 'color': "#64748b"},
                {'range': [1010, 1050], 'color': "#94a3b8"}
            ]
        }
    ))
    fig.update_layout(height=150, margin=dict(t=0, b=0), paper_bgcolor='rgba(0,0,0,0)', font=dict(color="#f1f5f9"))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Detailed metrics
st.markdown('<div class="section-header">📈 Detailed Weather Metrics</div>', unsafe_allow_html=True)
col5, col6, col7, col8 = st.columns(4)
with col5:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Visibility", f"{weather_data['visibility']/1000:.1f} km")
    st.metric("Cloud Cover", f"{weather_data['clouds']['all']}%")
    st.markdown("</div>", unsafe_allow_html=True)
with col6:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    rain = weather_data.get('rain', {}).get('1h', 0)
    snow = weather_data.get('snow', {}).get('1h', 0)
    st.metric("Rain (1h)", f"{rain} mm")
    st.metric("Snow (1h)", f"{snow} mm")
    st.markdown("</div>", unsafe_allow_html=True)
with col7:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    sunrise = datetime.fromtimestamp(weather_data['sys']['sunrise']).strftime('%H:%M')
    sunset = datetime.fromtimestamp(weather_data['sys']['sunset']).strftime('%H:%M')
    st.metric("Sunrise", sunrise)
    st.metric("Sunset", sunset)
    st.markdown("</div>", unsafe_allow_html=True)
with col8:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Temperature Range", f"{weather_data['main']['temp_min']:.1f}{temp_unit} - {weather_data['main']['temp_max']:.1f}{temp_unit}")
    st.metric("Dew Point", f"{weather_data['main']['temp'] - 5:.1f}{temp_unit}")
    st.markdown("</div>", unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📅 5-Day Forecast", "📊 Analytics", "🌍 Air Quality", "📋 Historical Data", "🗺️ Map View"])

with tab1:
    st.markdown('<div class="section-header">📅 5-Day Weather Forecast</div>', unsafe_allow_html=True)
    forecast_df = pd.DataFrame(forecast_data)
    forecast_df['datetime'] = pd.to_datetime(forecast_df['dt_txt'])
    forecast_df['date'] = forecast_df['datetime'].dt.date
    forecast_df['time'] = forecast_df['datetime'].dt.strftime('%H:%M')

    daily = []
    for date in forecast_df['date'].unique()[:5]:
        day_data = forecast_df[forecast_df['date'] == date]
        daily.append({
            'Date': date,
            'Min Temp': f"{day_data['main_temp'].min():.1f}{temp_unit}",
            'Max Temp': f"{day_data['main_temp'].max():.1f}{temp_unit}",
            'Avg Temp': f"{day_data['main_temp'].mean():.1f}{temp_unit}",
            'Condition': day_data['weather_main'].mode()[0] if len(day_data['weather_main']) > 0 else 'Unknown',
            'Humidity': f"{day_data['main_humidity'].mean():.1f}%",
            'Wind': f"{day_data['wind_speed'].mean():.1f} {speed_unit}"
        })
    st.dataframe(pd.DataFrame(daily), use_container_width=True)

    if show_forecast_charts:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=forecast_df['datetime'], y=forecast_df['main_temp'], mode='lines+markers', name='Temperature', line=dict(color='#FF6B6B')))
        fig.update_layout(
            title='Temperature Forecast',
            xaxis_title='Date/Time',
            yaxis_title=f'Temperature ({temp_unit})',
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color="#f1f5f9")
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 🌡️ Next 24 Hours")
    next_24 = forecast_df[forecast_df['datetime'] <= datetime.now() + timedelta(hours=24)].head(8)
    cols = st.columns(8)
    for i, (_, row) in enumerate(next_24.iterrows()):
        with cols[i]:
            st.markdown(f"**{row['time']}**")
            st.markdown(f"{row['weather_main']}")
            st.markdown(f"**{row['main_temp']:.1f}{temp_unit}**")
            st.markdown(f"💧 {row['main_humidity']}%")

with tab2:
    st.markdown('<div class="section-header">📊 Weather Analytics</div>', unsafe_allow_html=True)
    temps = [f['main_temp'] for f in forecast_data]
    humidities = [f['main_humidity'] for f in forecast_data]
    times = [f['dt_txt'] for f in forecast_data]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=times, y=temps, mode='lines', name='Temperature', yaxis='y', line=dict(color='#FF6B6B')))
    fig.add_trace(go.Scatter(x=times, y=humidities, mode='lines', name='Humidity', yaxis='y2', line=dict(color='#3B82F6')))
    fig.update_layout(
        title='Temperature & Humidity Trend',
        xaxis=dict(title='Date/Time'),
        yaxis=dict(
            title=f'Temperature ({temp_unit})',
            title_font=dict(color='#FF6B6B'),
            tickfont=dict(color='#FF6B6B')
        ),
        yaxis2=dict(
            title='Humidity (%)',
            title_font=dict(color='#3B82F6'),
            tickfont=dict(color='#3B82F6'),
            overlaying='y',
            side='right'
        ),
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#f1f5f9")
    )
    st.plotly_chart(fig, use_container_width=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1: st.metric("Avg Temp", f"{np.mean(temps):.1f}{temp_unit}")
    with col2: st.metric("Max Temp", f"{max(temps):.1f}{temp_unit}")
    with col3: st.metric("Min Temp", f"{min(temps):.1f}{temp_unit}")
    with col4: st.metric("Avg Humidity", f"{np.mean(humidities):.1f}%")

with tab3:
    if show_air_quality:
        st.markdown('<div class="section-header">🌍 Air Quality Index</div>', unsafe_allow_html=True)
        aqi = air_quality['aqi']
        level = air_quality['level']
        color = air_quality['color']

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=aqi,
            title={'text': f"Air Quality: {level}", 'font': {'color': '#f1f5f9'}},
            number={'font': {'color': '#f1f5f9'}},
            gauge={
                'axis': {'range': [0, 200], 'tickcolor': '#f1f5f9'},
                'bar': {'color': color},
                'steps': [
                    {'range': [0, 50], 'color': '#00E400'},
                    {'range': [50, 100], 'color': '#FFFF00'},
                    {'range': [100, 150], 'color': '#FF7E00'},
                    {'range': [150, 200], 'color': '#FF0000'}
                ]
            }
        ))
        fig.update_layout(height=250, paper_bgcolor='rgba(0,0,0,0)', font=dict(color="#f1f5f9"))
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 🏭 Pollution Components")
        comp_df = pd.DataFrame([
            {"Component": "PM2.5", "Value": air_quality['components']['pm2_5'], "Unit": "µg/m³"},
            {"Component": "PM10", "Value": air_quality['components']['pm10'], "Unit": "µg/m³"},
            {"Component": "CO", "Value": air_quality['components']['co'], "Unit": "µg/m³"},
            {"Component": "NO₂", "Value": air_quality['components']['no2'], "Unit": "µg/m³"},
            {"Component": "O₃", "Value": air_quality['components']['o3'], "Unit": "µg/m³"},
            {"Component": "SO₂", "Value": air_quality['components']['so2'], "Unit": "µg/m³"},
        ])
        st.dataframe(comp_df, use_container_width=True)

with tab4:
    st.markdown('<div class="section-header">📋 Historical Data (Last 7 Days)</div>', unsafe_allow_html=True)
    st.dataframe(historical_data, use_container_width=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=historical_data['Date'], y=historical_data['Max Temp (°C)'], mode='lines+markers', name='Max Temp', line=dict(color='#FF6B6B')))
    fig.add_trace(go.Scatter(x=historical_data['Date'], y=historical_data['Min Temp (°C)'], mode='lines+markers', name='Min Temp', line=dict(color='#4D96FF')))
    fig.update_layout(
        title='Historical Temperature',
        xaxis_title='Date',
        yaxis_title='Temperature (°C)',
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#f1f5f9")
    )
    st.plotly_chart(fig, use_container_width=True)

    csv = historical_data.to_csv(index=False)
    st.download_button("📥 Download Historical Data", data=csv, file_name=f"weather_{selected_city}.csv", mime="text/csv")

with tab5:
    st.markdown('<div class="section-header">🗺️ Map View</div>', unsafe_allow_html=True)
    lat = weather_data['coord']['lat']
    lon = weather_data['coord']['lon']

    # Create a simple world map with the city location marked
    fig = go.Figure()

    # Add world map background
    fig.add_trace(go.Scattergeo(
        lon = [0],
        lat = [0],
        mode = 'markers',
        marker = dict(size = 0.1, color = 'rgba(0,0,0,0)'),
        showlegend=False,
        hoverinfo='none'
    ))

    # Add the city marker
    fig.add_trace(go.Scattergeo(
        lon = [lon],
        lat = [lat],
        mode = 'markers+text',
        marker = dict(
            size = 15,
            color = '#ef4444',
            symbol = 'circle'
        ),
        text = [f"{selected_city}"],
        textposition = "top center",
        textfont = dict(color='white', size=12),
        name = selected_city
    ))

    fig.update_layout(
        title = f'Location: {selected_city}, {selected_country}',
        geo = dict(
            projection_type = 'natural earth',
            showland = True,
            landcolor = '#1e293b',
            oceancolor = '#0f172a',
            showocean = True,
            showcountries = True,
            countrycolor = '#334155',
            coastlinecolor = '#334155',
            showframe = False,
            bgcolor = '#0f172a'
        ),
        height = 500,
        margin = dict(l=0, r=0, t=30, b=0),
        paper_bgcolor = '#0f172a',
        font = dict(color="#f1f5f9")
    )

    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Latitude", f"{lat:.4f}°")
        st.metric("Longitude", f"{lon:.4f}°")
    with col2:
        st.metric("Country", selected_country)
        st.metric("Elevation", f"{random.randint(0, 500)} m")

# Footer
st.markdown("---")
st.markdown(f"🌤️ **Weather Intelligence Pro** • Simulated Data • Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")