# pollutant: (unit, [(conc_low, conc_high, aqi_low, aqi_high), ...])
BREAKPOINTS = {
    "PM2.5": [(0,30,0,50),(31,60,51,100),(61,90,101,200),(91,120,201,300),(121,250,301,400),(251,500,401,500)],
    "PM10":  [(0,50,0,50),(51,100,51,100),(101,250,101,200),(251,350,201,300),(351,430,301,400),(431,600,401,500)],
    "NO2":   [(0,40,0,50),(41,80,51,100),(81,180,101,200),(181,280,201,300),(281,400,301,400),(401,800,401,500)],
    "SO2":   [(0,40,0,50),(41,80,51,100),(81,380,101,200),(381,800,201,300),(801,1600,301,400),(1601,2620,401,500)],
    "CO":    [(0,1,0,50),(1.1,2,51,100),(2.1,10,101,200),(10.1,17,201,300),(17.1,34,301,400),(34.1,50,401,500)],
}
CATEGORIES = [(50,"Good","Enjoy outdoor activity"),(100,"Satisfactory","Sensitive people: take it easy"),
              (200,"Moderate","Reduce long outdoor exertion"),(300,"Poor","Avoid outdoor exercise; mask up"),
              (400,"Very Poor","Stay indoors where possible"),(500,"Severe","Health emergency - avoid all exposure")]

def sub_index(pollutant, conc):
    for clo, chi, alo, ahi in BREAKPOINTS[pollutant]:
        if conc <= chi:
            return alo + (ahi - alo) * (conc - clo) / (chi - clo)
    return 500.0

def aqi(readings):
    subs = {p: sub_index(p, c) for p, c in readings.items()}
    dominant = max(subs, key=subs.get)
    return subs, dominant, subs[dominant]

def main():
    stations = {
        "City Centre": {"PM2.5": 142, "PM10": 218, "NO2": 96, "SO2": 44, "CO": 2.8},
        "Riverside":   {"PM2.5": 48, "PM10": 82, "NO2": 52, "SO2": 21, "CO": 1.2},
        "Industrial":  {"PM2.5": 196, "PM10": 342, "NO2": 164, "SO2": 310, "CO": 6.4},
        "Hill Park":   {"PM2.5": 22, "PM10": 41, "NO2": 28, "SO2": 9, "CO": 0.6},
    }
    for station, readings in stations.items():
        subs, dominant, overall = aqi(readings)
        cat, advice = next((c, a) for limit, c, a in CATEGORIES if overall <= limit)
        detail = "  ".join(f"{p}={v:.0f}" for p, v in subs.items())
        print(f"{station:<13} AQI {overall:5.0f}  {cat:<13} dominant: {dominant}")
        print(f"{'':<13} sub-indices: {detail}")
        print(f"{'':<13} advice: {advice}\n")

if __name__ == "__main__":
    main()
